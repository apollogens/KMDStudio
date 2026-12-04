"""Editable Word components for the bounded document brief."""

import io
import keyword
import re
import tokenize
import xml.etree.ElementTree as ET
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from design import EDITORIAL_MODES
from guard import check_png
from ooxml import MAIN_RELS, ROOT_RELS, R, content_types, element, q, relationships, val, w
from raster import RASTER_EDGE
from spec import COLUMN_GAP_MM, column_ranges, figure_width

SYNTAX_ROLES = {
    tokenize.STRING: "syntax_string", tokenize.NUMBER: "syntax_number",
    tokenize.COMMENT: "syntax_comment", tokenize.OP: "syntax_operator",
}
CALLOUT_COLORS = {
    "definition": "accent", "info": "info", "success": "success", "warning": "warning",
    "takeaway": "primary",
}
PARAGRAPH_STYLES = {"lead": "Lead", "note": "Note", "emphasis": "Emphasis"}
CODE_INSET_TWIPS = 240


def twips(mm):
    return round(mm * 1440 / 25.4)


def page_text_width(margin_mm):
    return twips(210) - 2 * twips(margin_mm)


def table_column_widths(block, width):
    weights = block.get("column_weights", [1] * len(block["headers"]))
    total = sum(weights)
    widths = [width * weight // total for weight in weights]
    widths[-1] += width - sum(widths)
    return widths


def run(paragraph, text, *, bold=False, color=None):
    item = w("r", paragraph)
    if bold or color:
        props = w("rPr", item)
        if bold:
            w("b", props)
        if color:
            val("color", props, color)
    for piece in re.split(r"([\n\t])", text):
        if piece == "\n":
            w("br", item)
        elif piece == "\t":
            w("tab", item)
        elif piece:
            element("w:t", item, piece, xml_space="preserve")
    return item


def paragraph(parent, style="Normal", text=None, *, new_page=False, number=None,
              keep=False, keep_lines=False, align=None, before=None, rule=None, right_indent=None):
    node = w("p", parent)
    props = w("pPr", node)
    val("pStyle", props, style)
    if keep:
        w("keepNext", props)
    if keep_lines:
        w("keepLines", props)
    if new_page:
        w("pageBreakBefore", props)
    if number is not None:
        num = w("numPr", props)
        val("ilvl", num, 0)
        val("numId", num, number)
    if rule:
        w("bottom", w("pBdr", props), val="single", sz=12, space=5, color=rule)
    if before is not None:
        w("spacing", props, before=before * 20)
    if right_indent is not None:
        w("ind", props, right=right_indent)
    if align:
        val("jc", props, align)
    if text is not None:
        run(node, text)
    return node


def highlighted(text, *, stable_fstrings=False):
    offsets = [0]
    for line in text.split("\n"):
        offsets.append(offsets[-1] + len(line) + 1)
    cursor = 0
    # Keep a formatted literal as one span across the PEP 701 tokenization change.
    fstring_start = None
    fstring_depth = 0
    try:
        for token in tokenize.generate_tokens(io.StringIO(text).readline):
            kind = tokenize.tok_name[token.type] if stable_fstrings else None
            start = token.start
            if kind == "FSTRING_START":
                if fstring_depth == 0:
                    fstring_start = start
                fstring_depth += 1
                continue
            if fstring_depth:
                if kind != "FSTRING_END":
                    continue
                fstring_depth -= 1
                if fstring_depth:
                    continue
                start = fstring_start
                role = "syntax_string"
            elif token.type == tokenize.NAME and keyword.iskeyword(token.string):
                role = "syntax_keyword"
            else:
                role = SYNTAX_ROLES.get(token.type)
            if role:
                start = offsets[start[0] - 1] + start[1]
                end = offsets[token.end[0] - 1] + token.end[1]
                if cursor < start:
                    yield text[cursor:start], None
                yield text[start:end], role
                cursor = end
    except (tokenize.TokenError, IndentationError):
        pass
    if cursor < len(text):
        yield text[cursor:], None


class WordLayout:
    def __init__(self, spec, assets, design):
        self.spec = spec
        self.assets = assets
        self.design = design
        self.editorial = spec.get("mode") in EDITORIAL_MODES
        self.colors = design["colors"]
        self.type = design["typography"]
        self.spacing = design["spacing"]
        self.margin = twips(self.spacing["margin_mm"])
        self.width = page_text_width(self.spacing["margin_mm"])
        self.media = {}
        self.images = 0
        self.numberings = []
        self.document = w("document")
        if self.colors["background"] != "FFFFFF":
            w("background", self.document, color=self.colors["background"])
        self.body = w("body", self.document)

    def style(self, root, identity, label, *, size, font, color, before=0, after=0,
              bold=False, italic=False, keep=False, fill=None, outline=None, line=None,
              inset=None, rule=None, tracking=None, align=None, panel_padding=False,
              bottom_padding=None, practice_rules=False):
        style = w("style", root, type="paragraph", styleId=identity,
                  **({"default": 1} if identity == "Normal" else {}))
        val("name", style, label)
        if identity != "Normal":
            val("next", style, "Normal")
        if identity in {"Title", "Subtitle", "Normal", "Heading1", "Heading2"}:
            w("qFormat", style)
        props = w("pPr", style)
        if keep:
            w("keepNext", props)
            w("keepLines", props)
        w("widowControl", props)
        if rule is not None or fill or practice_rules:
            borders = w("pBdr", props)
            if rule is not None:
                edge, color_role = rule
                w(edge, borders, val="single", sz=12, space=9 if fill else 6,
                  color=self.colors[color_role])
            elif panel_padding:
                for edge in ("top", "left", "bottom", "right"):
                    w(edge, borders, val="single", sz=4, space=6, color=fill)
            elif fill:
                w("left", borders, val="single", sz=4, space=9, color=fill)
            if bottom_padding is not None:
                w("bottom", borders, val="single", sz=4, space=bottom_padding, color=fill)
            if practice_rules:
                for edge in ("bottom", "between"):
                    w(edge, borders, val="single", sz=4, space=2, color=self.colors["border"])
        if fill:
            w("shd", props, val="clear", color="auto", fill=fill)
        w("spacing", props, before=round(before * 20), after=round(after * 20),
          line=round((line or self.type["body_line_percent"]) * 2.4), lineRule="auto")
        if inset:
            w("ind", props, left=inset, right=inset)
        if align:
            val("jc", props, align)
        if outline is not None:
            val("outlineLvl", props, outline)
        text_style = w("rPr", style)
        w("rFonts", text_style, ascii=font, hAnsi=font, eastAsia=font, cs=font)
        if bold:
            w("b", text_style)
        if italic:
            w("i", text_style)
        val("color", text_style, color)
        if tracking is not None:
            val("spacing", text_style, tracking)
        val("sz", text_style, size * 2)
        val("szCs", text_style, size * 2)
        val("lang", text_style, self.spec["language"])

    def styles(self):
        root = w("styles")
        defaults = w("docDefaults", root)
        default_text = w("rPr", w("rPrDefault", defaults))
        val("lang", default_text, self.spec["language"])
        gap, para = self.spacing["component_pt"], self.spacing["paragraph_pt"]
        tint = self.colors["surface"]

        def role(identity, label, family, color, **formatting):
            font = {"display": "heading", "subheading": "body", "lead": "body",
                    "code": "monospace"}.get(family, family)
            settings = {
                "size": self.type.get(family + "_pt", self.type["body_pt"]),
                "font": self.type.get(family + "_font", self.type[font + "_font"]),
                "color": self.colors[color],
                "bold": self.type.get(family + "_weight", self.type["body_weight"]) == "bold",
                "tracking": self.type.get(family + "_tracking_twips"),
                "align": self.type.get(family + "_align"),
            }
            self.style(root, identity, label, **(settings | formatting))

        role("Normal", "Normal", "body", "text", after=para)
        role("Title", "Title", "display", "primary", after=gap, keep=True,
             line=self.type["display_line_percent"])
        role("Subtitle", "Subtitle", "subheading", "secondary", bold=False, after=gap * 2)
        role("Heading1", "heading 1", "heading", "primary", before=gap + 5, after=para,
             keep=True, outline=0, line=self.type["heading_line_percent"])
        role("Heading2", "heading 2", "subheading", "accent", before=gap, after=para // 2,
             keep=True, outline=1, line=self.type["heading_line_percent"])

        cover = self.design["composition"]["cover"]
        label_rule = ("bottom", "accent") if cover in {"panel", "rule"} else None
        panel = {"fill": self.colors["primary"], "inset": 320} if cover == "panel" else {}
        cover_text = "on_primary" if panel else "primary"
        role("CoverLabel", "Cover label", "caption", "accent", before=gap * 4, after=gap * 2,
             bold=True, keep=True, rule=label_rule)
        role("CoverTitle", "Cover title", "display", cover_text, before=gap, after=gap,
             keep=True, line=self.type["display_line_percent"], **panel)
        role("CoverSubtitle", "Cover subtitle", "subheading", cover_text, bold=False,
             after=gap, keep=True, line=140, **panel)
        lead = {"size": self.type.get("lead_pt", self.type["body_pt"] + 2),
                "line": self.type.get("lead_line_percent"),
                "italic": self.type.get("lead_style") == "italic"}
        role("CoverLead", "Cover introduction", "lead", "text", before=gap * 2, after=gap, **lead)
        role("CoverMark", "Cover illustration", "caption", "accent", after=gap, keep=True)

        role("Caption", "Caption", "caption", "muted", after=para,
             line=self.type.get("caption_line_percent"))
        role("Lead", "Lead paragraph", "lead", "secondary", after=gap, **lead)
        role("Note", "Note", "caption", "muted", after=para)
        role("Emphasis", "Emphasis paragraph", "body", "primary", bold=True, after=para)
        role("ListParagraph", "List Paragraph", "body", "text", after=para // 2 + 1)
        for tone, color in CALLOUT_COLORS.items():
            style = "Callout" + tone.title()
            label = tone.capitalize() + " callout"
            panel = {"fill": tint, "inset": 230, "rule": ("left", color)}
            role(style + "Title", label + " title", "body", color, before=gap, after=2,
                 bold=True, keep=True, **panel)
            role(style + "Text", label + " text", "body", "text", after=gap, **panel)
        role("Code", "Code", "code", "code_text", before=2, after=gap,
             fill=self.colors["code_background"], line=self.type["code_line_percent"],
             inset=CODE_INSET_TWIPS,
             bottom_padding=self.spacing.get("code_bottom_padding_pt"))
        role("TableText", "Table text", "body", "text", after=0)
        role("TableHeader", "Table header", "body", "primary", bold=True, after=0)
        rule = ("left", "border")
        role("DiagramTitle", "Diagram step", "body", "accent", bold=True, keep=True, after=2,
             rule=rule, inset=230)
        role("DiagramText", "Diagram explanation", "body", "text", after=para // 2,
             rule=rule, inset=230)
        role("DiagramArrow", "Diagram arrow", "body", "accent", bold=True, before=1, after=2,
             keep=True, line=110)
        role("RunningText", "Running text", "caption", "muted")
        if self.editorial:
            ink_panel = {"fill": self.colors["primary"], "inset": 300, "panel_padding": True}
            role("PanelHeading", "Section panel", "heading", "on_primary", before=gap,
                 after=gap, keep=True, outline=0, line=self.type["heading_line_percent"],
                 **ink_panel)
            role("MetadataLabel", "Metadata label", "metadata", "accent", after=2, keep=True,
                 line=self.type.get("metadata_line_percent"))
            role("MetadataValue", "Metadata value", "body", "text", after=para,
                 size=self.type["metadata_pt"] + 1)
            for tone, color, panel in (("Ink", "on_primary", ink_panel),
                                       ("Light", "primary", ink_panel | {"fill": tint})):
                role(f"Highlight{tone}", f"{tone} highlight", "display", color,
                     size=min(54, self.type["display_pt"]), before=gap, after=0, keep=True,
                     line=self.type["display_line_percent"], **panel)
                role(f"Highlight{tone}Label", f"{tone} highlight label", "metadata", color,
                     after=gap, line=self.type.get("metadata_line_percent"), **panel)
            if any(block["kind"] == "highlight" and block.get("tone") == "plain"
                   for block in self.spec["blocks"]):
                role("HighlightPlain", "Unshaded highlight", "display", "primary",
                     before=gap // 2, keep=True, size=min(54, self.type["display_pt"]),
                     line=self.type["display_line_percent"])
                role("HighlightPlainLabel", "Unshaded highlight label", "metadata", "muted",
                     after=gap, line=self.type.get("metadata_line_percent"))
            custom_sizes = {(block.get("tone", "light"), block["value_pt"])
                            for block in self.spec["blocks"] if "value_pt" in block}
            for tone, size in sorted(custom_sizes):
                color = "on_primary" if tone == "ink" else "primary"
                panel = ({} if tone == "plain" else
                         ink_panel | {"fill": self.colors["primary" if tone == "ink" else "surface"]})
                role(f"Highlight{tone.title()}Value{size}", f"{tone.title()} highlight value {size}",
                     "display", color, size=size, keep=True, line=self.type["display_line_percent"],
                     before=gap // 2 if tone == "plain" else gap, after=0, **panel)
            if any("workspace_lines" in block for block in self.spec["blocks"]):
                role("PracticeLine", "Practice line", "body", "text", before=3, after=3,
                     line=145, practice_rules=True)
        return root

    def add_list(self, items, kind, *, before=None):
        number = len(self.numberings) + 1
        self.numberings.append(kind)
        first = None
        for text in items:
            current = paragraph(self.body, "ListParagraph", text, number=number,
                                before=before if first is None else None)
            if first is None:
                first = current
        return first

    def numbering(self):
        root = w("numbering")
        lists = (("bullet", "•"), ("decimal", "%1."), ("bullet", "□"))
        for index, (formatting, marker) in enumerate(lists):
            abstract = w("abstractNum", root, abstractNumId=index)
            val("multiLevelType", abstract, "singleLevel")
            level = w("lvl", abstract, ilvl=0)
            val("start", level, 1)
            val("numFmt", level, formatting)
            val("lvlText", level, marker)
            val("lvlJc", level, "left")
            props = w("pPr", level)
            w("tab", w("tabs", props), val="num", pos=400)
            w("ind", props, left=400, hanging=250)
        restart = self.numberings.count(1) > 1
        for index, kind in enumerate(self.numberings, 1):
            number = w("num", root, numId=index)
            val("abstractNumId", number, kind)
            if kind == 1 and restart:
                val("startOverride", w("lvlOverride", number, ilvl=0), 1)
        return root

    def picture(self, parent, asset, description, mm, height_mm=None):
        if asset not in self.media:
            self.media[asset] = len(self.media) + 1
        self.images += 1
        width, height = check_png(self.assets[asset], max_edge=RASTER_EDGE)
        cx, cy = mm * 36000, round(mm * 36000 * height / width)
        if height_mm is not None:
            cy = height_mm * 36000
        inline = element("wp:inline", w("drawing", w("r", parent)),
                         distT=0, distB=0, distL=0, distR=0)
        element("wp:extent", inline, cx=cx, cy=cy)
        element("wp:docPr", inline, id=self.images, name=asset, descr=description)
        frame = element("wp:cNvGraphicFramePr", inline)
        element("a:graphicFrameLocks", frame, noChangeAspect=1)
        graphic = element("a:graphic", inline)
        graphic_data = element("a:graphicData", graphic,
                               uri="http://schemas.openxmlformats.org/drawingml/2006/picture")
        picture = element("pic:pic", graphic_data)
        props = element("pic:nvPicPr", picture)
        element("pic:cNvPr", props, id=0, name=asset)
        element("pic:cNvPicPr", props)
        fill = element("pic:blipFill", picture)
        element("a:blip", fill, r_embed=f"rIdImage{self.media[asset]}")
        if height_mm is not None:
            horizontal = max(0, round(50000 * (width * cy - height * cx) / (width * cy)))
            vertical = max(0, round(50000 * (height * cx - width * cy) / (height * cx)))
            element("a:srcRect", fill, l=horizontal, t=vertical, r=horizontal, b=vertical)
        element("a:fillRect", element("a:stretch", fill))
        shape = element("pic:spPr", picture)
        transform = element("a:xfrm", shape)
        element("a:off", transform, x=0, y=0)
        element("a:ext", transform, cx=cx, cy=cy)
        element("a:avLst", element("a:prstGeom", shape, prst="rect"))

    def add_table(self, block, *, before=None):
        caption = block.get("caption")
        first = paragraph(self.body, "Caption", caption, keep=True, before=before) if caption else None
        table = self.table_container()
        props = w("tblPr", table)
        w("tblW", props, w=self.width, type="dxa")
        borders = w("tblBorders", props)
        comparison = block.get("presentation") == "comparison"
        edges = ("bottom", "insideH", "insideV") if comparison else ("bottom", "insideH")
        for edge in edges:
            w(edge, borders, val="single", sz=5, color=self.colors["border"])
        w("tblLayout", props, type="fixed")
        margins = w("tblCellMar", props)
        for edge in ("top", "left", "bottom", "right"):
            w(edge, margins, w=self.spacing["cell_pt"] * 20, type="dxa")
        grid = w("tblGrid", table)
        widths = table_column_widths(block, self.width)
        for width in widths:
            w("gridCol", grid, w=width)
        bars = block.get("bars")
        if bars:
            series = [int(row[bars["column"] - 1]) for row in block["rows"][:bars["through"]]]
            maximum = bars.get("maximum", max(series))
        for index, row in enumerate([block["headers"], *block["rows"]]):
            line = w("tr", table)
            row_props = w("trPr", line)
            w("cantSplit", row_props)
            if index == 0:
                w("tblHeader", row_props)
            alignments = block.get("column_alignments", [None] * len(widths))
            for column, (text, width, align) in enumerate(zip(row, widths, alignments, strict=True), 1):
                cell = w("tc", line)
                cell_props = w("tcPr", cell)
                w("tcW", cell_props, w=width, type="dxa")
                if index == 0:
                    w("shd", cell_props, val="clear", color="auto", fill=self.colors["surface"])
                style = "TableText" if index else "TableHeader"
                keep = index == 0 or (block.get("keep_rows") and index < len(block["rows"]))
                item = paragraph(cell, style, text, keep=keep, align=align)
                if bars and column == bars["column"] and 1 <= index <= len(series):
                    usable = width - 2 * self.spacing["cell_pt"] * 20
                    length = usable * series[index - 1] // maximum
                    if length:
                        self.add_data_bar(cell, usable - length, keep=keep)
                if first is None:
                    first = item
        return first

    def add_data_bar(self, cell, indent, *, keep):
        props = w("pPr", w("p", cell))
        if keep:
            w("keepNext", props)
        w("bottom", w("pBdr", props), val="single", sz=28, space=0, color=self.colors["accent"])
        w("spacing", props, before=0, after=0, line=120, lineRule="exact")
        w("ind", props, left=0, right=indent)

    def table_container(self):
        if self.editorial and len(self.body) and self.body[-1].tag == q("w:tbl"):
            props = w("pPr", w("p", self.body))
            w("spacing", props, before=0, after=0, line=160, lineRule="exact")
        return w("tbl", self.body)

    def paired_cells(self, right_percent):
        table = self.table_container()
        props = w("tblPr", table)
        w("tblW", props, w=self.width, type="dxa")
        w("tblLayout", props, type="fixed")
        margins = w("tblCellMar", props)
        for edge in ("top", "left", "bottom", "right"):
            w(edge, margins, w=self.spacing["cell_pt"] * 20, type="dxa")
        grid = w("tblGrid", table)
        right_width = self.width * right_percent // 100
        widths = (self.width - right_width, right_width)
        for width in widths:
            w("gridCol", grid, w=width)
        row = w("tr", table)
        w("cantSplit", w("trPr", row))
        left, right = w("tc", row), w("tc", row)
        for cell, width in zip((left, right), widths, strict=True):
            w("tcW", w("tcPr", cell), w=width, type="dxa")
        return left, right

    def add_sidebar(self, block):
        left, right = self.paired_cells(100 - block["sidebar_percent"])
        w("shd", left[0], val="clear", color="auto", fill=self.colors["surface"])
        first = None
        for item in block["items"]:
            label = paragraph(left, "MetadataLabel", item["label"])
            if first is None:
                first = label
            paragraph(left, "MetadataValue", item["value"])
        paragraph(right, "Normal", block["text"])
        return first

    def add_figure(self, figure, *, cover=False):
        parent = self.body
        paired = "side_text" in figure
        image_left = figure.get("image_side") == "left"
        if paired:
            share = figure.get("image_percent", 40)
            left, right = self.paired_cells(100 - share if image_left else share)
            parent, text_cell = (left, right) if image_left else (right, left)
            text = paragraph(text_cell, "Normal", figure["side_text"])
        alignment = figure.get("align", "center")
        plot = paragraph(parent, "Normal", keep=True, align=alignment)
        source_width, source_height = check_png(self.assets[figure["asset"]], max_edge=RASTER_EDGE)
        width = figure_width(figure, self.design, source_width, source_height, cover=cover)
        self.picture(plot, figure["asset"], figure["alt"], width, figure.get("height_mm"))
        paragraph(parent, "Caption", figure["caption"], align=alignment)
        return text if paired and not image_left else plot

    def page_section(self, parent, *, columns=1, continuous=False):
        section = w("sectPr", parent)
        if self.spec["design"].get("header"):
            element("w:headerReference", section, w_type="default", r_id="rIdHeader")
        element("w:footerReference", section, w_type="default", r_id="rIdFooter")
        if continuous:
            val("type", section, "continuous")
        w("pgSz", section, w=twips(210), h=twips(297))
        w("pgMar", section, top=self.margin, right=self.margin, bottom=self.margin,
          left=self.margin, header=twips(9), footer=twips(9), gutter=0)
        if columns == 2:
            w("cols", section, num=2, space=twips(COLUMN_GAP_MM), equalWidth=1)

    def section_break(self, columns):
        props = w("pPr", w("p", self.body))
        w("spacing", props, before=0, after=0, line=20, lineRule="exact")
        self.page_section(props, columns=columns, continuous=True)

    def add_block(self, block, *, previous_kind=None, heading_before=None):
        after_table = previous_kind == "table"
        match block["kind"]:
            case "cover":
                flowing = block.get("flow") == "continue"
                label = paragraph(self.body, "CoverLabel", block["label"], before=0 if flowing else None)
                if "icon" in block:
                    image = paragraph(self.body, "CoverMark")
                    self.picture(image, block["icon"], "", 27)
                image_first = block.get("image_position") == "before-title"
                if image_first:
                    self.add_figure(block["illustration"], cover=True)
                self.title(cover=True)
                paragraph(self.body, "CoverLead", block["lead"],
                          before=self.spacing["component_pt"] if flowing else None)
                if "illustration" in block and not image_first:
                    self.add_figure(block["illustration"], cover=True)
                if "caption" in block:
                    paragraph(self.body, "Caption", block["caption"])
                if len(self.spec["blocks"]) > 1 and not flowing:
                    w("br", w("r", w("p", self.body)), type="page")
                return label
            case "heading":
                chapter = block.get("chapter", False)
                new_page = block.get("new_page", False)
                ruled = chapter or (block["level"] == 1 and self.design["composition"]["heading_rule"])
                before = self.spacing["component_pt"] * 2 if chapter else heading_before
                panel = block.get("treatment") == "panel"
                return paragraph(
                    self.body, "PanelHeading" if panel else f"Heading{block['level']}", block["text"],
                    new_page=new_page, before=0 if new_page else before,
                    rule=self.colors["accent"] if ruled and not panel else None,
                )
            case "paragraph":
                before = self.spacing["component_pt"] if after_table else None
                style = PARAGRAPH_STYLES.get(block.get("role"), "Normal")
                measure = block.get("measure_percent")
                indent = None if measure is None else self.width * (100 - measure) // 100
                return paragraph(self.body, style, block["text"], before=before,
                                 keep_lines=block.get("keep_lines", False), right_indent=indent)
            case "list":
                kind = 2 if block.get("checklist") else int(block["ordered"])
                before = self.spacing["component_pt"] if block.get("space_before") else None
                return self.add_list(block["items"], kind, before=before)
            case "callout":
                style = "Callout" + block.get("tone", "definition").title()
                title = paragraph(self.body, style + "Title", block["title"])
                paragraph(self.body, style + "Text", block["text"])
                return title
            case "code":
                if "caption" in block:
                    first = paragraph(self.body, "Caption", block["caption"], keep=True)
                code = paragraph(self.body, "Code")
                if block["language"] == "python":
                    for text, role in highlighted(block["text"], stable_fstrings=self.editorial):
                        run(code, text, color=self.colors[role] if role else None)
                else:
                    run(code, block["text"])
                return first if "caption" in block else code
            case "table":
                separate = after_table or previous_kind == "diagram"
                before = self.spacing["component_pt"] if self.editorial and separate else None
                return self.add_table(block, before=before)
            case "diagram":
                before = self.spacing["component_pt"] if self.editorial and after_table else None
                caption = paragraph(self.body, "Caption", block["caption"], keep=True, before=before)
                for index, step in enumerate(block["steps"]):
                    if index:
                        paragraph(self.body, "DiagramArrow", "↓",
                                  align=block.get("connector_alignment", "center"))
                    paragraph(self.body, "DiagramTitle", step["label"])
                    paragraph(self.body, "DiagramText", step["detail"])
                return caption
            case "figure":
                return self.add_figure(block)
            case "sidebar":
                return self.add_sidebar(block)
            case "highlight":
                style = "Highlight" + block.get("tone", "light").title()
                value_style = style + f"Value{block['value_pt']}" if "value_pt" in block else style
                value = paragraph(self.body, value_style, block["value"])
                paragraph(self.body, style + "Label", block["label"])
                return value
            case "exercise":
                title = paragraph(self.body, "Heading2", block["title"])
                paragraph(self.body, "Normal", block["intro"], keep=True)
                self.add_list(block["steps"], 1)
                if "check" in block:
                    paragraph(self.body, "CalloutSuccessText", block["check"])
                for index in range(block.get("workspace_lines", 0)):
                    paragraph(self.body, "PracticeLine", keep=index < block["workspace_lines"] - 1)
                return title
        raise ValueError("block has no layout component")

    def title(self, *, cover=False):
        paragraph(self.body, "CoverTitle" if cover else "Title", self.spec["title"])
        if "subtitle" in self.spec:
            paragraph(self.body, "CoverSubtitle" if cover else "Subtitle", self.spec["subtitle"])

    def build(self):
        if self.spec["blocks"][0]["kind"] != "cover":
            self.title()
        ranges = column_ranges(self.spec)
        column_starts = {start for start, _ in ranges}
        column_ends = {end + 1 for _, end in ranges}
        column_spacing = {region["from"]: region["heading_before_pt"]
                          for region in self.spec.get("layout", {}).get("columns", [])
                          if "heading_before_pt" in region}
        columns = 1
        previous_kind = None
        for index, block in enumerate(self.spec["blocks"], 1):
            if index - 1 in column_starts or index - 1 in column_ends:
                self.section_break(columns)
                columns = 3 - columns
            first = self.add_block(block, previous_kind=previous_kind,
                                   heading_before=column_spacing.get(block["id"]))
            start = w("bookmarkStart", id=index, name="kmd_" + block["id"].replace("-", "_"))
            first.insert(1, start)
            w("bookmarkEnd", first, id=index)
            previous_kind = block["kind"]
        self.page_section(self.body, columns=columns, continuous=bool(ranges))
        relationships_list = list(MAIN_RELS)
        design = self.spec["design"]
        header = design.get("header")
        if header:
            relationships_list.append(("rIdHeader", R + "/header", "header1.xml"))
        modern = self.spec.get("word_compatibility") == "modern"
        if modern:
            relationships_list.append(("rIdSettings", R + "/settings", "settings.xml"))
        footer = w("ftr")
        footer_p = paragraph(footer, "RunningText", align="right")
        if "footer" in design:
            run(footer_p, design["footer"] + "  ·  ")
        run(w("fldSimple", footer_p, instr="PAGE"), "1")
        core = element("cp:coreProperties")
        element("dc:title", core, self.spec["title"])
        element("dc:description", core, self.spec["purpose"])
        element("dc:language", core, self.spec["language"])
        images = {}
        for asset, index in self.media.items():
            name = f"media/image{index}.png"
            relationships_list.append((f"rIdImage{index}", R + "/image", name))
            images["word/" + name] = self.assets[asset]
        parts = {
            "[Content_Types].xml": content_types(bool(header), bool(images), modern=modern),
            "_rels/.rels": relationships(ROOT_RELS),
            "word/_rels/document.xml.rels": relationships(relationships_list),
            "word/document.xml": self.document,
            "word/styles.xml": self.styles(),
            "word/numbering.xml": self.numbering(),
            "word/footer1.xml": footer,
            "docProps/core.xml": core,
        }
        if header:
            parts["word/header1.xml"] = w("hdr")
            paragraph(parts["word/header1.xml"], "RunningText", header)
        if modern:
            parts["word/settings.xml"] = w("settings")
            compat = w("compat", parts["word/settings.xml"])
            w("compatSetting", compat, name="compatibilityMode",
              uri="http://schemas.microsoft.com/office/word", val="15")
        result = io.BytesIO()
        with ZipFile(result, "w", compression=ZIP_DEFLATED) as package:
            contents = {name: ET.tostring(node, encoding="utf-8") for name, node in parts.items()}
            for name, data in (contents | images).items():
                entry = ZipInfo(name)
                entry.create_system = 0
                package.writestr(entry, data, compress_type=ZIP_DEFLATED)
        return result.getvalue()
