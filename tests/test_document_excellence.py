"""Focused contract and package checks for Word composition controls."""

import unittest
import xml.etree.ElementTree as ET

from test_kmdstudio import BUSINESS, rewrite_package

# isort: split
from guard import read_json, verified_assets
from layout import WordLayout
from ooxml import q
from review_docx import check_docx, read_archive, text_paragraphs
from spec import validate_spec

DOCUMENT = "word/document.xml"


class WordCompositionTests(unittest.TestCase):
    def setUp(self):
        self.assets = verified_assets()
        self.figure = {
            "kind": "figure", "id": "image", "asset": "code-xml",
            "alt": "A code icon", "caption": "A visual marker",
        }
        self.prose = {
            "kind": "paragraph", "id": "reading",
            "text": "Exact prose stays editable.", "measure_percent": 70,
        }

    def brief(self, *blocks, mode="hybrid"):
        return read_json(BUSINESS) | {
            "mode": mode,
            "design": {
                "profile": "swiss-minimal",
                "tokens": {"spacing": {"margin_mm": 22, "cell_pt": 6}},
            },
            "formats": ["docx"],
            "blocks": list(blocks),
            "acceptance": {
                "required_ids": [block["id"] for block in blocks],
                "criteria": ["Keep the exact editable text and reading order."],
            },
        }

    def build(self, brief):
        design = validate_spec(brief, self.assets)
        return WordLayout(brief, self.assets, design).build()

    def test_inline_cover_uses_maximum_natural_width_and_editable_crop(self):
        cover = {
            "kind": "cover", "id": "cover", "label": "Introduction", "lead": "A short lead.",
            "illustration": {key: self.figure[key] for key in ("asset", "alt", "caption")},
        }
        brief = self.brief(cover)
        document = check_docx(self.build(brief), self.assets, spec=brief)
        extent = next(document.iter(q("wp:extent")))
        self.assertEqual(extent.attrib, {"cx": "3960000", "cy": "3960000"})
        self.assertIsNone(next(document.iter(q("a:srcRect")), None))

        cover["illustration"]["height_mm"] = 90
        data = self.build(brief)
        document = check_docx(data, self.assets, spec=brief)
        check_docx(data, self.assets)
        self.assertEqual(next(document.iter(q("wp:extent"))).attrib,
                         {"cx": "5940000", "cy": "3240000"})
        self.assertEqual(next(document.iter(q("a:srcRect"))).attrib,
                         {"l": "0", "t": "22727", "r": "0", "b": "22727"})
        self.assertEqual(read_archive(data)["word/media/image1.png"], self.assets["code-xml"])
        self.assertEqual(text_paragraphs(document)[-1], self.figure["caption"])

    def test_paired_figure_keeps_each_declared_reading_order_and_prose_measure(self):
        for side in ("left", "right"):
            with self.subTest(side=side):
                figure = self.figure | {
                    "image_side": side, "image_percent": 55, "height_mm": 60,
                    "side_text": "Read the marker with this explanation.",
                }
                brief = self.brief(figure, self.prose)
                data = self.build(brief)
                document = check_docx(data, self.assets, spec=brief)
                check_docx(data, self.assets)
                row = next(document.iter(q("w:tr")))
                cells = row.findall(q("w:tc"))
                image_cell = cells[0 if side == "left" else 1]
                self.assertIsNotNone(next(image_cell.iter(q("w:drawing")), None))
                reading = [figure["caption"], figure["side_text"]]
                if side == "right":
                    reading.reverse()
                self.assertEqual(text_paragraphs(row), reading)
                self.assertEqual(next(image_cell.iter(q("wp:extent"))).attrib,
                                 {"cx": "3096000", "cy": "2160000"})
                self.assertEqual(next(document.iter(q("w:ind"))).attrib, {q("w:right"): "2823"})

    def test_validation_names_the_unsupported_controls(self):
        invalid_figures = (
            ({"image_side": "left"}, "requires side_text|require side_text"),
            ({"height_mm": 100, "side_text": "Context."}, "82 mm"),
            ({"height_mm": 15, "width_mm": 120}, "retain at least 25%"),
            ({"width_mm": 165, "side_text": "Context."}, "width_mm"),
        )
        for override, expected in invalid_figures:
            with self.subTest(override=override), self.assertRaisesRegex(ValueError, expected):
                validate_spec(self.brief(self.figure | override), self.assets)

        with self.assertRaisesRegex(ValueError, "structured figures require width_mm"):
            validate_spec(self.brief(self.figure, mode="structured"), self.assets)
        with self.assertRaisesRegex(ValueError, "creative or hybrid"):
            validate_spec(self.brief(self.prose, mode="structured"), self.assets)

        closing = {"kind": "paragraph", "id": "closing", "text": "End of this section."}
        brief = self.brief(self.prose, closing) | {
            "layout": {"columns": [{"from": "reading", "through": "closing"}]},
        }
        with self.assertRaisesRegex(ValueError, "measure_percent requires a full-width paragraph"):
            validate_spec(brief, self.assets)

    def test_package_only_review_rejects_malformed_or_misplaced_crop(self):
        data = self.build(self.brief(self.figure | {"width_mm": 100, "height_mm": 70}))
        original = read_archive(data)[DOCUMENT]
        cases = ("negative", "excessive", "asymmetric", "misplaced", "duplicate", "extra-attribute")
        for case in cases:
            with self.subTest(case=case):
                document = ET.fromstring(original)
                fill = next(document.iter(q("pic:blipFill")))
                rect = fill.find(q("a:srcRect"))
                match case:
                    case "negative":
                        rect.set("t", "-1")
                    case "excessive":
                        rect.set("t", "49999")
                        rect.set("b", "49999")
                    case "asymmetric":
                        rect.set("t", "0")
                    case "misplaced":
                        fill.remove(rect)
                        next(document.iter(q("wp:inline"))).append(rect)
                    case "duplicate":
                        ET.SubElement(fill, rect.tag, rect.attrib)
                    case "extra-attribute":
                        rect.set("data", "unapproved")
                changed = rewrite_package(data, {DOCUMENT: ET.tostring(document)})
                with self.assertRaises(ValueError):
                    check_docx(changed, self.assets)

    def test_brief_comparison_rejects_changed_measure_and_frame(self):
        brief = self.brief(self.figure | {"height_mm": 80}, self.prose)
        data = self.build(brief)
        original = read_archive(data)[DOCUMENT]
        document = ET.fromstring(original)
        next(document.iter(q("w:ind"))).set(q("w:right"), "2600")
        changed = rewrite_package(data, {DOCUMENT: ET.tostring(document)})
        with self.assertRaises(ValueError):
            check_docx(changed, self.assets, spec=brief)

        different_crop = self.build(self.brief(self.figure | {"height_mm": 81}, self.prose))
        with self.assertRaises(ValueError):
            check_docx(different_crop, self.assets, spec=brief)

    def test_package_only_review_rejects_out_of_range_or_unbookmarked_measure(self):
        data = self.build(self.brief(self.prose))
        original = read_archive(data)[DOCUMENT]
        document = ET.fromstring(original)
        next(document.iter(q("w:ind"))).set(q("w:right"), "-1")
        changed = rewrite_package(data, {DOCUMENT: ET.tostring(document)})
        with self.assertRaises(ValueError):
            check_docx(changed, self.assets)

        document = ET.fromstring(original)
        props = list(document.iter(q("w:pPr")))
        measure = props[-1].find(q("w:ind"))
        props[-1].remove(measure)
        props[0].append(measure)
        changed = rewrite_package(data, {DOCUMENT: ET.tostring(document)})
        with self.assertRaises(ValueError):
            check_docx(changed, self.assets)

    def test_diagram_connector_alignment_preserves_the_editable_sequence(self):
        diagram = {
            "kind": "diagram", "id": "sequence", "caption": "Sequence",
            "steps": [{"label": "Read", "detail": "Get the input."},
                      {"label": "Write", "detail": "Save the result."}],
        }
        classic = self.brief(diagram)
        candidate = self.brief(diagram | {"connector_alignment": "left"})
        classic_data = self.build(classic)
        classic_doc = check_docx(classic_data, self.assets, spec=classic)
        candidate_doc = check_docx(self.build(candidate), self.assets, spec=candidate)
        self.assertEqual(text_paragraphs(classic_doc, arrows=True),
                         text_paragraphs(candidate_doc, arrows=True))
        with self.assertRaisesRegex(ValueError, "connector alignment"):
            check_docx(classic_data, self.assets, spec=candidate)
