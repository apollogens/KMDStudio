"""Validate the fixed-canvas presentation brief and resolve KDL roles."""

from design import contrast, font_substitutions, resolve_design
from guard import PACKAGE, check_png, confined, read_json
from raster import RASTER_EDGE
from spec import validate_shape

EMU = 12700
P = "http://schemas.openxmlformats.org/presentationml/2006/main"
TABLE_URI = "http://schemas.openxmlformats.org/drawingml/2006/table"
DEFAULT_SIZE = (960, 540)
TEXT_KINDS = {"title", "text", "code"}
ALIGN = {"left": "l", "center": "ctr", "right": "r"}
TEXT_RECORD_LIMIT = 3000


def text_style(item, design):
    kind = item["kind"]
    typography = design["typography"]
    default = {"title": ("heading", 40, "primary"), "text": ("body", 24, "text"),
               "code": ("mono", 20, "code_text")}
    role, size, color = default[kind]
    fonts = {"heading": "heading_font", "body": "body_font", "mono": "monospace_font"}
    font = typography[fonts[item.get("font", role)]]
    return (font, item.get("pt", size), design["colors"][item.get("color", color)],
            item.get("bold", kind == "title"), ALIGN[item.get("align", "left")])


def intersects(first, second):
    x, y, w, h = first
    a, b, c, d = second
    return x < a + c and a < x + w and y < b + d and b < y + h


def contains(outer, inner):
    x, y, w, h = outer
    a, b, c, d = inner
    return x <= a and y <= b and a + c <= x + w and b + d <= y + h


def validate_presentation(spec, assets, available_fonts=()):
    schema = read_json(confined(PACKAGE, "schemas/presentation.schema.json", ".json", package=True))
    validate_shape(spec, schema, schema["$defs"])
    design = resolve_design(spec["design"], spec["mode"], available_fonts)
    requested_fonts = spec["design"].get("tokens", {}).get("typography", {})
    typography = design["typography"]
    if "monospace_font" not in requested_fonts:
        typography["monospace_font"] = "Courier New"
    substitutions = font_substitutions(spec["design"], available_fonts)
    for role in requested_fonts:
        typography[role] = substitutions.get(typography[role], typography[role])
    colors = design["colors"]
    width, height = spec.get("size", DEFAULT_SIZE)
    identities = set()
    used_assets = set()
    text_records = 0
    for slide in spec["slides"]:
        remember(identities, slide["id"])
        if "notes" in slide:
            text_records += len(slide["notes"].split("\n"))
        semantic = [item["kind"] for item in slide["items"] if item["kind"] not in {"rect", "line"}]
        if not semantic or semantic[0] != "title" or semantic.count("title") != 1:
            raise ValueError(f'{slide["id"]}: expected one title as the first semantic item')
        earlier = []
        for item in slide["items"]:
            identity, kind, box = item["id"], item["kind"], item["box"]
            remember(identities, identity)
            x, y, w, h = box
            if x + w > width or y + h > height or not max(w, h) or (
                kind != "line" and not min(w, h)
            ):
                raise ValueError(f"{identity}: invalid or off-canvas geometry")
            if kind == "line":
                # The complete stroke and arrowhead must fit around the segment endpoints.
                if x < 5 or y < 5 or x + w > width - 5 or y + h > height - 5:
                    raise ValueError(f"{identity}: line needs a five-point canvas inset")
            backdrop = colors[slide.get("background", "background")]
            for previous in earlier:
                if not intersects(box, previous["box"]):
                    continue
                if not previous.get("layer") or (kind in TEXT_KINDS and (
                    previous["kind"] != "rect" or not contains(previous["box"], box)
                )):
                    raise ValueError(f'{identity}: overlap with {previous["id"]}')
                if (previous["kind"] == "image" and kind in {"rect", "image"}
                        and contains(box, previous["box"])):
                    raise ValueError(f'{identity}: covers image {previous["id"]}')
                if previous["kind"] == "rect":
                    backdrop = colors[previous["fill"]]
            if kind in TEXT_KINDS:
                _, pt, foreground, _, _ = text_style(item, design)
                lines = item["text"].split("\n")
                text_records += len(lines)
                if len(lines) * pt > h:
                    raise ValueError(f"{identity}: insufficient height for explicit text lines")
                if kind == "code" and max(len(line.expandtabs(4)) for line in lines) * pt * 3 > w * 5:
                    raise ValueError(f"{identity}: insufficient width for a monospace code line")
                if contrast(foreground, backdrop) < 4.5:
                    raise ValueError(f"{identity}: insufficient text contrast")
            elif kind == "image":
                asset = item["asset"]
                if asset not in assets:
                    raise ValueError(f"{identity}: image is not approved")
                used_assets.add(asset)
                validate_crop(item, assets[asset])
            elif kind == "table":
                validate_table(item)
                text_records += len(item["headers"]) * (len(item["rows"]) + 1)
            earlier.append(item)
    if not set(spec["acceptance"]["required_ids"]) <= identities:
        raise ValueError("required presentation IDs are missing")
    if len(used_assets) > 3:
        raise ValueError("presentation exceeds three distinct image assets")
    if text_records > TEXT_RECORD_LIMIT:
        raise ValueError("presentation exceeds the editable text and table record limit")
    return design


def remember(identities, identity):
    if identity in identities:
        raise ValueError(f"{identity}: duplicate slide or item ID")
    identities.add(identity)


def validate_crop(item, image):
    left, top, right, bottom = item.get("crop", (0, 0, 0, 0))
    if left + right > 90000 or top + bottom > 90000:
        raise ValueError(f'{item["id"]}: crop must retain at least one tenth of each axis')
    aw, ah = check_png(image, max_edge=RASTER_EDGE)
    _, _, w, h = item["box"]
    ratio = aw * (100000 - left - right) * h / (ah * (100000 - top - bottom) * w)
    # Allow point rounding on small images while preventing unplanned stretching.
    if not .97 <= ratio <= 1.03:
        raise ValueError(f'{item["id"]}: image frame must preserve the cropped aspect ratio')


def validate_table(item):
    rows, headers = item["rows"], item["headers"]
    if len(set(headers)) != len(headers) or any(len(row) != len(headers) for row in rows):
        raise ValueError(f'{item["id"]}: table needs distinct headers and rectangular data')
    _, _, w, h = item["box"]
    if w // len(headers) < 50 or h // (len(rows) + 1) < item.get("pt", 18) + 12:
        raise ValueError(f'{item["id"]}: table cells are too small')
