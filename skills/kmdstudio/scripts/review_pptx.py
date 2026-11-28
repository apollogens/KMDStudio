"""Verify the closed package and editable content profile for generated PPTX files."""

import argparse
import io
import posixpath
import stat
import struct
import sys
import xml.etree.ElementTree as ET
import zlib
from zipfile import ZIP_STORED, BadZipFile, ZipFile

from design import FONT_FALLBACKS
from guard import (
    XML_LIMIT,
    bounded_read,
    confined,
    parse_xml,
    read_json,
    relative_parts,
    sha256,
    verified_assets,
    workspace,
)
from presentation_spec import (
    DEFAULT_SIZE,
    EMU,
    TABLE_URI,
    TEXT_KINDS,
    P,
    text_style,
    validate_presentation,
)
from raster import RASTER_LIMIT, verified_rasters

PPTX_LIMIT = 8 * 1024 * 1024
PART_LIMIT = 128

A = "http://schemas.openxmlformats.org/drawingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
REL = "http://schemas.openxmlformats.org/package/2006/relationships"
CT = "http://schemas.openxmlformats.org/package/2006/content-types"
XML = "http://www.w3.org/XML/1998/namespace"
CP = "http://schemas.openxmlformats.org/package/2006/metadata/core-properties"
DC = "http://purl.org/dc/elements/1.1/"

PRESENTATION = "ppt/presentation.xml"
MASTER = "ppt/slideMasters/slideMaster1.xml"
LAYOUT = "ppt/slideLayouts/slideLayout1.xml"
THEME = "ppt/theme/theme1.xml"
NOTES_THEME = "ppt/theme/theme2.xml"
PRESENTATION_PROPERTIES = "ppt/presProps.xml"
NOTES_MASTER = "ppt/notesMasters/notesMaster1.xml"
CORE = "docProps/core.xml"

SLIDE = "ppt/slides/slide{}.xml"
NOTES = "ppt/notesSlides/notesSlide{}.xml"
MEDIA = "ppt/media/{}.png"

CONTENT_TYPES = {
    PRESENTATION: "presentationml.presentation.main",
    MASTER: "presentationml.slideMaster",
    LAYOUT: "presentationml.slideLayout",
    THEME: "theme",
    NOTES_THEME: "theme",
    PRESENTATION_PROPERTIES: "presentationml.presProps",
    NOTES_MASTER: "presentationml.notesMaster",
}
OFFICE_TYPE = "application/vnd.openxmlformats-officedocument."
PACKAGE_TYPE = "application/vnd.openxmlformats-package."
# These four parts contain only fixed writer-owned markup. Review any change before updating a pin.
FIXED_PART_HASHES = {
    MASTER: "26f48029e79cef5dba5ea831477a40c09d50a6d43a46cb9bebc58993adee6e48",
    LAYOUT: "d60a3802a8d075cfb2c5c4d1f89b726615a64b483e3dee78e2a5066d5fd76f3a",
    THEME: "8ebe37a6bdd3496d10ce0d464de93b6ef44943dc7e4449208c20ecf9a297a912",
    NOTES_THEME: "8ebe37a6bdd3496d10ce0d464de93b6ef44943dc7e4449208c20ecf9a297a912",
    NOTES_MASTER: "51cbd35a7b7a2a83200ff727bcd2869e2581c85163ff6b0342138bef4679df16",
}

NAMESPACES = {"p": P, "a": A, "r": R, "cp": CP, "dc": DC, "xml": XML}

END_HEADER = struct.Struct("<4s4H2IH")
LOCAL_HEADER = struct.Struct("<4s5H3I2H")


def _central_directory(data):
    if not END_HEADER.size <= len(data) <= PPTX_LIMIT:
        raise ValueError("PPTX archive size is outside the supported range")
    end_offset = len(data) - END_HEADER.size
    signature, disk, start_disk, disk_entries, entries, size, start, comment = END_HEADER.unpack_from(
        data, end_offset
    )
    if (signature != b"PK\x05\x06" or disk or start_disk or comment or disk_entries != entries
            or not 1 <= entries <= PART_LIMIT or not entries * 46 <= size <= entries * (46 + 240)
            or data[end_offset - 20:end_offset - 16] == b"PK\x06\x07"
            or start + size != end_offset):
        raise ValueError("PPTX central directory is outside the supported profile")
    return entries, start


def _local_end(data, entry, offset, central_start):
    if entry.header_offset != offset or offset + LOCAL_HEADER.size > central_start:
        raise ValueError("PPTX local ZIP records are not contiguous")
    record = LOCAL_HEADER.unpack_from(data, offset)
    signature, version, flags, method, _, _, crc, compressed, expanded, name_size, size = record
    name_start = offset + LOCAL_HEADER.size
    name_end = name_start + name_size
    end = name_end + compressed
    if (signature != b"PK\x03\x04" or version != entry.extract_version or flags or method != ZIP_STORED or size
            or (crc, compressed, expanded) != (entry.CRC, entry.compress_size, entry.file_size)
            or end > central_start or data[name_start:name_end] != entry.filename.encode("ascii")):
        raise ValueError("PPTX local ZIP header differs from its directory record")
    return name_end, end


def _read_archive(data):
    count, central_start = _central_directory(data)
    with ZipFile(io.BytesIO(data)) as archive:
        entries = archive.infolist()
        if len(entries) != count or sum(entry.file_size for entry in entries) > PPTX_LIMIT:
            raise ValueError("PPTX archive exceeds entry or expanded size limits")
        parts = {}
        names = set()
        offset = 0
        for entry in sorted(entries, key=lambda item: item.header_offset):
            name = entry.orig_filename
            relative_parts(name)
            limit = RASTER_LIMIT if name.endswith(".png") else XML_LIMIT
            if (name != entry.filename or not name.isascii() or "\\" in name
                    or name.casefold() in names or entry.flag_bits or entry.volume
                    or entry.compress_type != ZIP_STORED or entry.compress_size != entry.file_size
                    or not 1 <= entry.file_size <= limit
                    or entry.extra or entry.comment or entry.external_attr & 16
                    or stat.S_IFMT(entry.external_attr >> 16) not in {0, stat.S_IFREG}):
                raise ValueError("PPTX archive contains an unsupported ZIP entry")
            names.add(name.casefold())
            start, offset = _local_end(data, entry, offset, central_start)
            content = data[start:offset]
            if zlib.crc32(content) != entry.CRC:
                raise ValueError("PPTX archive entry CRC differs from its directory record")
            parts[name] = content
        if offset != central_start:
            raise ValueError("PPTX archive contains unreferenced data")
    return parts


def _tag(namespace, local):
    return f"{{{namespace}}}{local}"


def _node(node, tag, attrs=None, *, text=None):
    if node.tag != tag or node.attrib != (attrs or {}) or node.text != text or node.tail:
        raise ValueError(f"Unexpected PPTX markup in {tag}")
    return node


def _children(node, *tags):
    if [child.tag for child in node] != list(tags):
        raise ValueError(f"Unexpected PPTX children in {node.tag}")
    return tuple(node)


def _q(name):
    prefix, local = name.split(":", 1)
    return _tag(NAMESPACES[prefix], local)


def _inspect(node, name, children=(), *, attrs=None, text=None):
    attrs = {} if attrs is None else {
        _q(key) if ":" in key else key: str(value) for key, value in attrs.items()
    }
    _node(node, _q(name), attrs, text=text)
    return _children(node, *map(_q, children))


def _check_geometry(node, box, name="a:xfrm", *, flip=False):
    offset, extent = _inspect(node, name, ("a:off", "a:ext"), attrs={"flipV": "1"} if flip else None)
    x, y, width, height = (value * EMU for value in box)
    _inspect(offset, "a:off", attrs={"x": x, "y": y})
    _inspect(extent, "a:ext", attrs={"cx": width, "cy": height})


def _check_solid(node, color):
    rgb, = _inspect(node, "a:solidFill", ("a:srgbClr",))
    _inspect(rgb, "a:srgbClr", attrs={"val": color})


def _records(parts, name, namespace, root_tag, types):
    root = _node(parse_xml(parts[name]), _tag(namespace, root_tag))
    records = {}
    for child in root:
        if not child.tag.startswith(f"{{{namespace}}}"):
            raise ValueError(f"Unexpected PPTX record in {name}")
        local = child.tag.partition("}")[2]
        if local not in types:
            raise ValueError(f"Unexpected PPTX record in {name}")
        keys = types[local]
        if set(child.attrib) != set(keys):
            raise ValueError(f"Unexpected PPTX record attributes in {name}")
        _node(child, child.tag, child.attrib)
        _children(child)
        key, *values = (child.get(attribute) for attribute in keys)
        if (local, key) in records:
            raise ValueError(f"Duplicate PPTX record in {name}")
        records[(local, key)] = tuple(values)
    return records


def _relationship_part(source):
    if not source:
        return "_rels/.rels"
    parent, name = posixpath.split(source)
    return f"{parent}/_rels/{name}.rels"


def _package_contract(slides):
    notes_used = any("notes" in slide for slide in slides)
    kinds = {path: OFFICE_TYPE + kind + "+xml" for path, kind in CONTENT_TYPES.items()
             if notes_used or path not in {NOTES_MASTER, NOTES_THEME}}
    kinds[CORE] = PACKAGE_TYPE + "core-properties+xml"
    sources = {
        "": [("rIdDocument", "officeDocument", PRESENTATION), ("rIdCore", "core", CORE)],
        PRESENTATION: [("rIdMaster", "slideMaster", MASTER)],
        MASTER: [("rIdLayout", "slideLayout", LAYOUT), ("rIdTheme", "theme", THEME)],
        LAYOUT: [("rIdMaster", "slideMaster", MASTER)],
    }
    if notes_used:
        sources[PRESENTATION].append(("rIdNotesMaster", "notesMaster", NOTES_MASTER))
        sources[NOTES_MASTER] = [("rIdTheme", "theme", NOTES_THEME)]
    used_assets = set()
    for number, slide in enumerate(slides, 1):
        path = SLIDE.format(number)
        kinds[path] = OFFICE_TYPE + "presentationml.slide+xml"
        sources[PRESENTATION].append((f"rIdSlide{number}", "slide", path))
        edges = sources[path] = [("rIdLayout", "slideLayout", LAYOUT)]
        if "notes" in slide:
            notes = NOTES.format(number)
            kinds[notes] = OFFICE_TYPE + "presentationml.notesSlide+xml"
            edges.append(("rIdNotes", "notesSlide", notes))
            sources[notes] = [("rIdMaster", "notesMaster", NOTES_MASTER), ("rIdSlide", "slide", path)]
        image_ids = _image_ids(slide)
        used_assets.update(image_ids)
        edges.extend((rid, "image", MEDIA.format(asset)) for asset, rid in image_ids.items())
    sources[PRESENTATION].append(("rIdProps", "presProps", PRESENTATION_PROPERTIES))
    return kinds, sources, used_assets


def _image_ids(slide):
    assets = dict.fromkeys(item["asset"] for item in slide["items"] if item["kind"] == "image")
    return {asset: f"rIdImage{index}" for index, asset in enumerate(assets, 1)}


def _check_types(parts, kinds, used_assets):
    records = _records(parts, "[Content_Types].xml", CT, "Types", {
        "Default": ("Extension", "ContentType"),
        "Override": ("PartName", "ContentType"),
    })
    expected = {("Default", "xml"): ("application/xml",),
                ("Default", "rels"): (PACKAGE_TYPE + "relationships+xml",)}
    if used_assets:
        expected[("Default", "png")] = ("image/png",)
    expected.update({("Override", "/" + path): (kind,) for path, kind in kinds.items()})
    if records != expected:
        raise ValueError("PPTX content types differ from the package profile")


def _check_relationships(parts, sources):
    for source, edges in sources.items():
        name = _relationship_part(source)
        observed = _records(parts, name, REL, "Relationships", {"Relationship": ("Id", "Type", "Target")})
        expected = []
        for identity, kind, target in edges:
            rel_type = REL + "/metadata/core-properties" if kind == "core" else R + "/" + kind
            relative = posixpath.relpath(target, posixpath.dirname(source) or ".")
            expected.append((("Relationship", identity), (rel_type, relative)))
        if list(observed.items()) != expected:
            raise ValueError(f"PPTX relationships differ from the package profile in {name}")


def _check_presentation(parts, spec):
    core = parse_xml(parts[CORE])
    title, language = _inspect(core, "cp:coreProperties", ("dc:title", "dc:language"))
    _inspect(title, "dc:title", text=spec["title"])
    _inspect(language, "dc:language", text=spec["language"])
    presentation = parse_xml(parts[PRESENTATION])
    names = ["p:sldMasterIdLst"]
    has_notes = any("notes" in slide for slide in spec["slides"])
    if has_notes:
        names.append("p:notesMasterIdLst")
    master, *notes, slide_ids, slide_size, notes_size = _inspect(
        presentation, "p:presentation", (*names, "p:sldIdLst", "p:sldSz", "p:notesSz")
    )
    entry, = _inspect(master, "p:sldMasterIdLst", ("p:sldMasterId",))
    _inspect(entry, "p:sldMasterId", attrs={"id": 2147483648, "r:id": "rIdMaster"})
    if has_notes:
        entry, = _inspect(notes[0], "p:notesMasterIdLst", ("p:notesMasterId",))
        _inspect(entry, "p:notesMasterId", attrs={"r:id": "rIdNotesMaster"})
    indexes = _inspect(slide_ids, "p:sldIdLst", ("p:sldId",) * len(spec["slides"]))
    for index, entry in enumerate(indexes, 1):
        _inspect(entry, "p:sldId", attrs={"id": 255 + index, "r:id": f"rIdSlide{index}"})
    width, height = spec.get("size", DEFAULT_SIZE)
    _inspect(slide_size, "p:sldSz", attrs={"cx": width * EMU, "cy": height * EMU})
    _inspect(notes_size, "p:notesSz", attrs={"cx": 540 * EMU, "cy": 720 * EMU})


def _check_color_mapping(node):
    mapping, = _inspect(node, "p:clrMapOvr", ("a:masterClrMapping",))
    _inspect(mapping, "a:masterClrMapping")


def _check_tree(tree, shape_tags):
    group_record, group_properties, *shapes = _inspect(
        tree, "p:spTree", ("p:nvGrpSpPr", "p:grpSpPr", *shape_tags)
    )
    common, specific, props = _inspect(
        group_record, "p:nvGrpSpPr", ("p:cNvPr", "p:cNvGrpSpPr", "p:nvPr")
    )
    _inspect(common, "p:cNvPr", attrs={"id": 1, "name": ""})
    _inspect(specific, "p:cNvGrpSpPr")
    _inspect(props, "p:nvPr")
    _inspect(group_properties, "p:grpSpPr")
    return shapes


def _check_nonvisual(node, suffix, index, name, *, kind=None, alt=None):
    specific_tag = f"p:cNv{suffix}Pr"
    common, specific, metadata = _inspect(
        node, f"p:nv{suffix}Pr", ("p:cNvPr", specific_tag, "p:nvPr")
    )
    attrs = {"id": index, "name": name}
    if alt is not None:
        attrs["descr"] = alt
    _inspect(common, "p:cNvPr", attrs=attrs)
    _inspect(specific, specific_tag, attrs={"txBox": 1} if kind in {"text", "code"} else None)
    if kind in {"title", "notes"}:
        placeholder, = _inspect(metadata, "p:nvPr", ("p:ph",))
        attrs = {"type": "title"} if kind == "title" else {"type": "body", "idx": 1}
        _inspect(placeholder, "p:ph", attrs=attrs)
    else:
        _inspect(metadata, "p:nvPr")


def _check_preset(node, preset):
    values, = _inspect(node, "a:prstGeom", ("a:avLst",), attrs={"prst": preset})
    _inspect(values, "a:avLst")


def _check_text(node, tag, expected_text, lang, style, *, in_table=False):
    lines = expected_text.split("\n")
    body, list_style, *paragraphs = _inspect(node, tag, ("a:bodyPr", "a:lstStyle", *("a:p",) * len(lines)))
    horizontal, vertical, anchor = (101600, 63500, "ctr") if in_table else (0, 0, "t")
    autosize, = _inspect(body, "a:bodyPr", ("a:noAutofit",), attrs={
        "lIns": horizontal, "tIns": vertical, "rIns": horizontal, "bIns": vertical,
        "wrap": "square", "anchor": anchor,
    })
    _inspect(autosize, "a:noAutofit")
    _inspect(list_style, "a:lstStyle")
    font, size, color, bold, align = style
    scripts = ("a:latin", "a:ea", "a:cs")
    for paragraph, expected in zip(paragraphs, lines, strict=True):
        formatting, run = _inspect(paragraph, "a:p", ("a:pPr", "a:r"))
        _inspect(formatting, "a:pPr", attrs={"algn": align})
        run_props, value = _inspect(run, "a:r", ("a:rPr", "a:t"))
        foreground, *typefaces = _inspect(run_props, "a:rPr", ("a:solidFill", *scripts), attrs={
            "lang": lang, "sz": size * 100, "b": int(bold),
        })
        _check_solid(foreground, color)
        for typeface, script in zip(typefaces, scripts, strict=True):
            _inspect(typeface, script, attrs={"typeface": font})
        _inspect(value, "a:t", text=expected or None)


def _check_shape(node, item, index, language, design):
    kind = item["kind"]
    if kind == "line":
        meta, properties = _inspect(node, "p:cxnSp", ("p:nvCxnSpPr", "p:spPr"))
        _check_nonvisual(meta, "CxnSp", index, item["id"])
        geometry, preset, stroke = _inspect(properties, "p:spPr", ("a:xfrm", "a:prstGeom", "a:ln"))
        _check_geometry(geometry, item["box"], flip=item.get("flip", False))
        _check_preset(preset, "line")
        arrow = ("a:tailEnd",) if item.get("arrow") else ()
        color, *ends = _inspect(stroke, "a:ln", ("a:solidFill", *arrow), attrs={"w": 2 * EMU})
        _check_solid(color, design["colors"][item["color"]])
        if ends:
            _inspect(ends[0], "a:tailEnd", attrs={"type": "triangle"})
        return
    is_text = kind in TEXT_KINDS
    content = ("p:txBody",) if is_text else ()
    meta, properties, *body = _inspect(node, "p:sp", ("p:nvSpPr", "p:spPr", *content))
    _check_nonvisual(meta, "Sp", index, item["id"], kind=kind)
    fill_tag = "a:noFill" if is_text else "a:solidFill"
    geometry, preset, color, stroke = _inspect(properties, "p:spPr", ("a:xfrm", "a:prstGeom", fill_tag, "a:ln"))
    _check_geometry(geometry, item["box"])
    _check_preset(preset, "rect")
    line_fill, = _inspect(stroke, "a:ln", ("a:noFill",))
    _inspect(line_fill, "a:noFill")
    if is_text:
        _inspect(color, "a:noFill")
        _check_text(body[0], "p:txBody", item["text"], language, text_style(item, design))
    else:
        _check_solid(color, design["colors"][item["fill"]])


def _check_picture(node, item, index, relationship):
    meta, bitmap, properties = _inspect(node, "p:pic", ("p:nvPicPr", "p:blipFill", "p:spPr"))
    _check_nonvisual(meta, "Pic", index, item["id"], alt=item["alt"])
    blip, crop, stretch = _inspect(bitmap, "p:blipFill", ("a:blip", "a:srcRect", "a:stretch"))
    _inspect(blip, "a:blip", attrs={"r:embed": relationship})
    _inspect(crop, "a:srcRect", attrs=dict(zip("ltrb", item.get("crop", (0, 0, 0, 0)), strict=True)))
    fill_rect, = _inspect(stretch, "a:stretch", ("a:fillRect",))
    _inspect(fill_rect, "a:fillRect")
    geometry, preset = _inspect(properties, "p:spPr", ("a:xfrm", "a:prstGeom"))
    _check_geometry(geometry, item["box"])
    _check_preset(preset, "rect")


def _equal_spans(points, count):
    ends = [index * points * EMU // count for index in range(count + 1)]
    return (end - start for start, end in zip(ends[:-1], ends[1:], strict=True))


def _check_table(node, item, index, language, design):
    meta, geometry, graphic = _inspect(node, "p:graphicFrame", ("p:nvGraphicFramePr", "p:xfrm", "a:graphic"))
    _check_nonvisual(meta, "GraphicFrame", index, item["id"])
    _check_geometry(geometry, item["box"], "p:xfrm")
    data, = _inspect(graphic, "a:graphic", ("a:graphicData",))
    table, = _inspect(data, "a:graphicData", ("a:tbl",), attrs={"uri": TABLE_URI})
    rows = [item["headers"], *item["rows"]]
    properties, grid, *observed = _inspect(table, "a:tbl", ("a:tblPr", "a:tblGrid", *("a:tr",) * len(rows)))
    _inspect(properties, "a:tblPr", attrs={"firstRow": 1})
    count = len(item["headers"])
    width, height = item["box"][2:]
    columns = _inspect(grid, "a:tblGrid", ("a:gridCol",) * count)
    for column, span in zip(columns, _equal_spans(width, count), strict=True):
        _inspect(column, "a:gridCol", attrs={"w": span})
    font, size, colors = design["typography"]["body_font"], item.get("pt", 18), design["colors"]
    for number, (row, values, span) in enumerate(zip(observed, rows, _equal_spans(height, len(rows)), strict=True)):
        cells = _inspect(row, "a:tr", ("a:tc",) * count, attrs={"h": span})
        is_header = number == 0
        style = (font, size, colors["on_primary" if is_header else "text"], is_header, "l")
        for cell, value in zip(cells, values, strict=True):
            body, props = _inspect(cell, "a:tc", ("a:txBody", "a:tcPr"))
            _check_text(body, "a:txBody", value, language, style, in_table=True)
            fill, = _inspect(props, "a:tcPr", ("a:solidFill",), attrs={
                "marL": 8 * EMU, "marR": 8 * EMU, "marT": 5 * EMU, "marB": 5 * EMU, "anchor": "ctr",
            })
            _check_solid(fill, colors["primary" if is_header else "surface"])


def _check_slide(root, slide, spec, design):
    common, mapping = _inspect(root, "p:sld", ("p:cSld", "p:clrMapOvr"))
    background, tree = _inspect(common, "p:cSld", ("p:bg", "p:spTree"), attrs={"name": slide["id"]})
    properties, = _inspect(background, "p:bg", ("p:bgPr",))
    color, effects = _inspect(properties, "p:bgPr", ("a:solidFill", "a:effectLst"))
    _check_solid(color, design["colors"][slide.get("background", "background")])
    _inspect(effects, "a:effectLst")
    kinds = {"image": "p:pic", "table": "p:graphicFrame", "line": "p:cxnSp"}
    items = slide["items"]
    shapes = _check_tree(tree, [kinds.get(item["kind"], "p:sp") for item in items])
    image_ids = _image_ids(slide)
    for index, (item, shape) in enumerate(zip(items, shapes, strict=True), 2):
        if item["kind"] == "image":
            _check_picture(shape, item, index, image_ids[item["asset"]])
        elif item["kind"] == "table":
            _check_table(shape, item, index, spec["language"], design)
        else:
            _check_shape(shape, item, index, spec["language"], design)
    _check_color_mapping(mapping)


def _check_notes(root, text, language):
    common, mapping = _inspect(root, "p:notes", ("p:cSld", "p:clrMapOvr"))
    tree, = _inspect(common, "p:cSld", ("p:spTree",))
    shape, = _check_tree(tree, ("p:sp",))
    meta, properties, body = _inspect(shape, "p:sp", ("p:nvSpPr", "p:spPr", "p:txBody"))
    _check_nonvisual(meta, "Sp", 2, "Notes", kind="notes")
    _inspect(properties, "p:spPr")
    _check_text(body, "p:txBody", text, language, ("Arial", 14, "202B36", False, "l"))
    _check_color_mapping(mapping)


def check_pptx(data, spec, assets, design):
    """Check a generated presentation against the validated brief and approved assets."""
    parts = _read_archive(data)
    slides = spec["slides"]
    kinds, relationships, used_assets = _package_contract(slides)
    media = {MEDIA.format(asset): assets[asset] for asset in used_assets}
    expected = {"[Content_Types].xml", *kinds, *media, *map(_relationship_part, relationships)}
    if parts.keys() != expected:
        raise ValueError("PPTX package contains unexpected or missing parts")
    _check_types(parts, kinds, used_assets)
    _check_relationships(parts, relationships)
    _inspect(parse_xml(parts[PRESENTATION_PROPERTIES]), "p:presentationPr")
    for path in FIXED_PART_HASHES.keys() & parts.keys():
        if sha256(parts[path]) != FIXED_PART_HASHES[path]:
            raise ValueError(f"Unexpected static PPTX markup in {path}")
    if any(parts[path] != data for path, data in media.items()):
        raise ValueError("PPTX image bytes differ from the approved assets")
    _check_presentation(parts, spec)
    for number, slide in enumerate(slides, 1):
        _check_slide(parse_xml(parts[SLIDE.format(number)]), slide, spec, design)
        if "notes" in slide:
            _check_notes(parse_xml(parts[NOTES.format(number)]), slide["notes"], spec["language"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, help="absolute, approved local workspace")
    parser.add_argument("--spec", required=True, help="relative UTF-8 presentation brief")
    parser.add_argument("--input", required=True, help="relative generated PPTX file")
    parser.add_argument("--asset-manifest", help="relative reviewed illustration manifest")
    parser.add_argument("--asset-manifest-sha256", help="trusted SHA-256 of that manifest")
    parser.add_argument("--available-font", action="append", default=[], choices=sorted(FONT_FALLBACKS),
                        help="declare a renderer-verified optional family with regular and bold faces")
    opts = parser.parse_args()
    try:
        root = workspace(opts.root)
        brief = confined(root, opts.spec, ".json")
        path = confined(root, opts.input, ".pptx")
        if (opts.asset_manifest is None) != (opts.asset_manifest_sha256 is None):
            raise ValueError("both illustration manifest options are required together")
        assets = verified_assets()
        if opts.asset_manifest is not None:
            assets.update(verified_rasters(root, opts.asset_manifest, opts.asset_manifest_sha256))
        spec = read_json(brief)
        design = validate_presentation(spec, assets, opts.available_font)
        check_pptx(bounded_read(path, PPTX_LIMIT), spec, assets, design)
    except (ValueError, OSError, ET.ParseError, BadZipFile, NotImplementedError) as exc:
        print(f"BLOCKED: {exc}", file=sys.stderr)
        return 2
    print("PASS: PPTX package profile and editable brief content verified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
