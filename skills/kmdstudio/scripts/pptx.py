"""Emit a bounded native Transitional PresentationML package."""

import io
import xml.etree.ElementTree as ET
from zipfile import ZIP_STORED, ZipFile, ZipInfo

from ooxml import CT, MIME, NS, ROOT_RELS, R, element, relationships
from presentation_spec import DEFAULT_SIZE, EMU, TABLE_URI, TEXT_KINDS, P, text_style

NS["p"] = P
ET.register_namespace("p", P)

FIXED_TYPES = {
    "ppt/presentation.xml": "presentation.main",
    "ppt/presProps.xml": "presProps",
    "ppt/slideMasters/slideMaster1.xml": "slideMaster",
    "ppt/slideLayouts/slideLayout1.xml": "slideLayout",
    "ppt/theme/theme1.xml": "theme",
    "docProps/core.xml": "core",
}
NOTES_MASTER = "ppt/notesMasters/notesMaster1.xml"
SLIDE_MASTER = "ppt/slideMasters/slideMaster1.xml"
SLIDE_LAYOUT = "ppt/slideLayouts/slideLayout1.xml"
THEME = "ppt/theme/theme1.xml"
NOTES_THEME = "ppt/theme/theme2.xml"
COLOR_MAP = dict(bg1="lt1", tx1="dk1", bg2="lt2", tx2="dk2",
                 accent1="accent1", accent2="accent2", accent3="accent3",
                 accent4="accent4", accent5="accent5", accent6="accent6",
                 hlink="hlink", folHlink="folHlink")


def xml(node):
    return ET.tostring(node, encoding="utf-8")


def write_rels(parts, path, *records):
    parts[path] = relationships([(key, R + "/" + kind, target) for key, kind, target in records])


def types(declarations, images):
    root = ET.Element("Types", xmlns=CT)
    defaults = {"rels": "application/vnd.openxmlformats-package.relationships+xml",
                "xml": "application/xml"}
    if images:
        defaults["png"] = "image/png"
    for suffix, mime in defaults.items():
        ET.SubElement(root, "Default", Extension=suffix, ContentType=mime)
    for path, kind in declarations.items():
        if kind == "core":
            mime = "application/vnd.openxmlformats-package.core-properties+xml"
        else:
            family = "theme" if kind == "theme" else "presentationml." + kind
            mime = MIME + family + "+xml"
        ET.SubElement(root, "Override", PartName="/" + path, ContentType=mime)
    return root


def fill(parent, color):
    element("a:srgbClr", element("a:solidFill", parent), val=color)


def shape_tree(parent, name=None, background=None):
    common = element("p:cSld", parent, **({"name": name} if name else {}))
    if background:
        bg = element("p:bgPr", element("p:bg", common))
        fill(bg, background)
        element("a:effectLst", bg)
    tree = element("p:spTree", common)
    nv = element("p:nvGrpSpPr", tree)
    element("p:cNvPr", nv, id=1, name="")
    element("p:cNvGrpSpPr", nv)
    element("p:nvPr", nv)
    element("p:grpSpPr", tree)
    return tree


def color_override(parent):
    element("a:masterClrMapping", element("p:clrMapOvr", parent))


def theme():
    root = element("a:theme", name="KMDStudio")
    theme_elements = element("a:themeElements", root)
    scheme = element("a:clrScheme", theme_elements, name="KMDStudio")
    palette = dict(dk1="202B36", lt1="FFFFFF", dk2="173B55", lt2="ECF3F6",
                   accent1="125D68", accent2="532244", accent3="196049", accent4="83450E",
                   accent5="205C78", accent6="3A5061", hlink="125D68", folHlink="532244")
    for key, value in palette.items():
        element("a:srgbClr", element("a:" + key, scheme), val=value)
    fonts = element("a:fontScheme", theme_elements, name="KMDStudio")
    for role in ("majorFont", "minorFont"):
        group = element("a:" + role, fonts)
        for script, font in (("latin", "Arial"), ("ea", ""), ("cs", "")):
            element("a:" + script, group, typeface=font)
    style = element("a:fmtScheme", theme_elements, name="KMDStudio")
    for role in ("fillStyleLst", "lnStyleLst", "effectStyleLst", "bgFillStyleLst"):
        group = element("a:" + role, style)
        for _ in range(3):
            if role == "effectStyleLst":
                element("a:effectLst", element("a:effectStyle", group))
            else:
                target = element("a:ln", group, w=12700) if role == "lnStyleLst" else group
                element("a:schemeClr", element("a:solidFill", target), val="phClr")
    return root


def masters(parts, notes):
    master = element("p:sldMaster")
    shape_tree(master)
    element("p:clrMap", master, **COLOR_MAP)
    layouts = element("p:sldLayoutIdLst", master)
    element("p:sldLayoutId", layouts, id=2147483649, r_id="rIdLayout")
    parts[SLIDE_MASTER] = master
    layout = element("p:sldLayout", type="blank", preserve=1)
    shape_tree(layout, "Blank")
    color_override(layout)
    parts[SLIDE_LAYOUT] = layout
    parts[THEME] = theme()
    write_rels(parts, "ppt/slideMasters/_rels/slideMaster1.xml.rels",
               ("rIdLayout", "slideLayout", "../slideLayouts/slideLayout1.xml"),
               ("rIdTheme", "theme", "../theme/theme1.xml"))
    write_rels(parts, "ppt/slideLayouts/_rels/slideLayout1.xml.rels",
               ("rIdMaster", "slideMaster", "../slideMasters/slideMaster1.xml"))
    if notes:
        # PowerPoint uses a distinct physical theme for the notes master.
        parts[NOTES_THEME] = parts[THEME]
        notes_master = element("p:notesMaster")
        tree = shape_tree(notes_master)
        note_body(tree, "", "en", on_master=True)
        element("p:clrMap", notes_master, **COLOR_MAP)
        parts[NOTES_MASTER] = notes_master
        write_rels(parts, "ppt/notesMasters/_rels/notesMaster1.xml.rels",
                   ("rIdTheme", "theme", "../theme/theme2.xml"))


def nonvisual(tree, prefix, number, name, *, kind="", alt=None):
    nv = element("p:nv" + prefix + "Pr", tree)
    element("p:cNvPr", nv, id=number, name=name, **({"descr": alt} if alt else {}))
    tag = "p:cNv" + prefix + "Pr"
    if kind in {"text", "code"}:
        element(tag, nv, txBox=1)
    else:
        element(tag, nv)
    props = element("p:nvPr", nv)
    if kind == "title":
        element("p:ph", props, type="title")
    if kind == "notes":
        element("p:ph", props, type="body", idx=1)


def transform(parent, box, tag="a:xfrm", flip=False):
    x, y, width, height = (value * EMU for value in box)
    xfrm = element(tag, parent, **({"flipV": 1} if flip else {}))
    element("a:off", xfrm, x=x, y=y)
    element("a:ext", xfrm, cx=width, cy=height)


def geometry(parent, kind="rect"):
    element("a:avLst", element("a:prstGeom", parent, prst=kind))


def text_body(parent, tag, text, language, style, *, in_table=False):
    font, size, rgb, bold, align = style
    body = element(tag, parent)
    horizontal, vertical = (8 * EMU, 5 * EMU) if in_table else (0, 0)
    props = element("a:bodyPr", body, lIns=horizontal, tIns=vertical, rIns=horizontal,
                    bIns=vertical, wrap="square", anchor="ctr" if in_table else "t")
    element("a:noAutofit", props)
    element("a:lstStyle", body)
    for line in text.split("\n"):
        paragraph = element("a:p", body)
        element("a:pPr", paragraph, algn=align)
        run = element("a:r", paragraph)
        rpr = element("a:rPr", run, lang=language, sz=size * 100, b=int(bold))
        fill(rpr, rgb)
        for script in ("latin", "ea", "cs"):
            element("a:" + script, rpr, typeface=font)
        element("a:t", run, text=line)


def note_body(tree, text, language, *, on_master=False):
    shape = element("p:sp", tree)
    nonvisual(shape, "Sp", 2, "Notes", kind="notes")
    properties = element("p:spPr", shape)
    if on_master:
        transform(properties, (36, 300, 468, 360))
        geometry(properties)
    text_body(shape, "p:txBody", text, language, ("Arial", 14, "202B36", False, "l"))


def write_table(tree, item, number, language, colors, font):
    frame = element("p:graphicFrame", tree)
    nonvisual(frame, "GraphicFrame", number, item["id"])
    transform(frame, item["box"], "p:xfrm")
    data = element("a:graphicData", element("a:graphic", frame), uri=TABLE_URI)
    table = element("a:tbl", data)
    element("a:tblPr", table, firstRow=1)
    grid = element("a:tblGrid", table)
    rows = [item["headers"], *item["rows"]]
    width, height = (value * EMU for value in item["box"][2:])
    columns = len(rows[0])
    for index in range(columns):
        element("a:gridCol", grid, w=width * (index + 1) // columns - width * index // columns)
    for index, content in enumerate(rows):
        row = element("a:tr", table, h=height * (index + 1) // len(rows) - height * index // len(rows))
        for value in content:
            cell = element("a:tc", row)
            style = (font, item.get("pt", 18), colors["text" if index else "on_primary"],
                     index == 0, "l")
            text_body(cell, "a:txBody", value, language, style, in_table=True)
            properties = element("a:tcPr", cell, marL=8 * EMU, marR=8 * EMU,
                                 marT=5 * EMU, marB=5 * EMU, anchor="ctr")
            fill(properties, colors["surface" if index else "primary"])


def write_picture(tree, item, number, rid):
    picture = element("p:pic", tree)
    nonvisual(picture, "Pic", number, item["id"], alt=item["alt"])
    bitmap = element("p:blipFill", picture)
    element("a:blip", bitmap, r_embed=rid)
    crop = item.get("crop", (0, 0, 0, 0))
    element("a:srcRect", bitmap, **dict(zip("ltrb", crop, strict=True)))
    element("a:fillRect", element("a:stretch", bitmap))
    properties = element("p:spPr", picture)
    transform(properties, item["box"])
    geometry(properties)


def write_shape(tree, item, number, language, design):
    kind = item["kind"]
    colors = design["colors"]
    connector = kind == "line"
    shape = element("p:cxnSp" if connector else "p:sp", tree)
    nonvisual(shape, "CxnSp" if connector else "Sp", number, item["id"], kind=kind)
    properties = element("p:spPr", shape)
    transform(properties, item["box"], flip=item.get("flip", False))
    geometry(properties, "line" if connector else "rect")
    if connector:
        line = element("a:ln", properties, w=2 * EMU)
        fill(line, colors[item["color"]])
        if item.get("arrow"):
            element("a:tailEnd", line, type="triangle")
    elif kind == "rect":
        fill(properties, colors[item["fill"]])
        element("a:noFill", element("a:ln", properties))
    elif kind in TEXT_KINDS:
        element("a:noFill", properties)
        element("a:noFill", element("a:ln", properties))
        text_body(shape, "p:txBody", item["text"], language, text_style(item, design))


def write_slide(parts, slide, index, language, design):
    colors = design["colors"]
    root = element("p:sld")
    tree = shape_tree(root, slide["id"], colors[slide.get("background", "background")])
    assets = dict.fromkeys(item["asset"] for item in slide["items"] if item["kind"] == "image")
    ids = {name: f"rIdImage{i}" for i, name in enumerate(assets, 1)}
    for number, item in enumerate(slide["items"], 2):
        if item["kind"] == "image":
            write_picture(tree, item, number, ids[item["asset"]])
        elif item["kind"] == "table":
            write_table(tree, item, number, language, colors, design["typography"]["body_font"])
        else:
            write_shape(tree, item, number, language, design)
    color_override(root)
    parts[f"ppt/slides/slide{index}.xml"] = root
    rels = [("rIdLayout", "slideLayout", "../slideLayouts/slideLayout1.xml")]
    if "notes" in slide:
        notes = element("p:notes")
        note_body(shape_tree(notes), slide["notes"], language)
        color_override(notes)
        parts[f"ppt/notesSlides/notesSlide{index}.xml"] = notes
        write_rels(parts, f"ppt/notesSlides/_rels/notesSlide{index}.xml.rels",
                   ("rIdMaster", "notesMaster", "../notesMasters/notesMaster1.xml"),
                   ("rIdSlide", "slide", f"../slides/slide{index}.xml"))
        rels.append(("rIdNotes", "notesSlide", f"../notesSlides/notesSlide{index}.xml"))
    rels.extend((rid, "image", f"../media/{name}.png") for name, rid in ids.items())
    write_rels(parts, f"ppt/slides/_rels/slide{index}.xml.rels", *rels)
    return assets


def build_pptx(spec, approved, design):
    slides, language = spec["slides"], spec["language"]
    has_notes = any("notes" in slide for slide in slides)
    declarations = FIXED_TYPES.copy()
    parts = {"_rels/.rels": relationships(ROOT_RELS)}
    # Word and PowerPoint have different main document paths.
    parts["_rels/.rels"][0].set("Target", "ppt/presentation.xml")
    masters(parts, has_notes)
    main = element("p:presentation")
    node = element("p:sldMasterIdLst", main)
    element("p:sldMasterId", node, id=2147483648, r_id="rIdMaster")
    rels = [("rIdMaster", "slideMaster", "slideMasters/slideMaster1.xml")]
    if has_notes:
        node = element("p:notesMasterIdLst", main)
        element("p:notesMasterId", node, r_id="rIdNotesMaster")
        declarations[NOTES_MASTER] = "notesMaster"
        declarations[NOTES_THEME] = "theme"
        rels.append(("rIdNotesMaster", "notesMaster", "notesMasters/notesMaster1.xml"))
    slide_ids = element("p:sldIdLst", main)
    images = {}
    for index, slide in enumerate(slides, 1):
        rid = f"rIdSlide{index}"
        element("p:sldId", slide_ids, id=255 + index, r_id=rid)
        declarations[f"ppt/slides/slide{index}.xml"] = "slide"
        rels.append((rid, "slide", f"slides/slide{index}.xml"))
        if "notes" in slide:
            declarations[f"ppt/notesSlides/notesSlide{index}.xml"] = "notesSlide"
        images.update({name: approved[name] for name in write_slide(
            parts, slide, index, language, design
        )})
    width, height = spec.get("size", DEFAULT_SIZE)
    element("p:sldSz", main, cx=width * EMU, cy=height * EMU)
    element("p:notesSz", main, cx=540 * EMU, cy=720 * EMU)
    parts["ppt/presentation.xml"] = main
    parts["ppt/presProps.xml"] = element("p:presentationPr")
    rels.append(("rIdProps", "presProps", "presProps.xml"))
    write_rels(parts, "ppt/_rels/presentation.xml.rels", *rels)
    core = element("cp:coreProperties")
    element("dc:title", core, text=spec["title"])
    element("dc:language", core, text=language)
    parts["docProps/core.xml"] = core
    parts["[Content_Types].xml"] = types(declarations, images)
    output = io.BytesIO()
    with ZipFile(output, "w", compression=ZIP_STORED) as package:
        members = {name: xml(node) for name, node in parts.items()}
        members.update({f"ppt/media/{name}.png": data for name, data in images.items()})
        for name, data in sorted(members.items()):
            entry = ZipInfo(name)
            entry.create_system = 0
            package.writestr(entry, data)
    return output.getvalue()
