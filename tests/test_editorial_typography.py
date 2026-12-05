import copy
import unittest
import xml.etree.ElementTree as ET

from test_kmdstudio import rewrite_package

# isort: split
from design import DOCX_AVAILABLE_FONTS, DOCX_FONT_FALLBACKS, FONT_FALLBACKS, font_substitutions
from guard import PACKAGE, parse_xml, read_json, verified_assets
from layout import WordLayout, highlighted
from ooxml import q, w
from review_docx import check_docx, paragraph_value, read_archive, text_paragraphs
from spec import validate_spec

FONTS = ("Manrope", "Manrope ExtraBold", "Manrope SemiBold", "Literata", "Alumni Sans",
         "Golos Text", "JetBrains Mono")
CODE = 'names = ["Anna", "Ёлка"]\nfor name in names:\n\tprint(name)'


def brief():
    blocks = [
        {"id": "intro", "kind": "cover", "label": "Лаборатория", "lead": "Сравним результаты.",
         "flow": "continue"},
        {"id": "method", "kind": "heading", "level": 1, "text": "Метод"},
        {"id": "summary", "kind": "paragraph", "role": "lead", "text": "Наблюдаем за списком."},
        {"id": "example", "kind": "code", "language": "python", "text": CODE, "caption": "Пример"},
        {"id": "score", "kind": "highlight", "tone": "plain", "value": "18", "label": "Примеры",
         "value_pt": 18},
        {"id": "practice", "kind": "exercise", "title": "Практика", "intro": "Добавьте имя.",
         "steps": ["Выберите имя.", "Дополните список."], "check": "Сверьте результат.",
         "workspace_lines": 3},
    ]
    return {
        "version": 1, "mode": "hybrid", "title": "Состав списка", "subtitle": "Опыт с именами",
        "language": "ru-RU", "purpose": "Сравнить результаты", "audience": "Студенты",
        "formats": ["docx"],
        "design": {"profile": "technical-modern", "tokens": {
            "typography": {
                "display_font": "Manrope", "display_weight": "extrabold",
                "heading_font": "Manrope", "heading_weight": "semibold",
                "subheading_font": "Alumni Sans", "lead_font": "Literata", "lead_pt": 15,
                "lead_weight": "bold", "lead_style": "italic", "lead_line_percent": 138,
                "body_font": "Golos Text", "monospace_font": "JetBrains Mono",
            },
            "spacing": {"code_bottom_padding_pt": 6},
        }},
        "blocks": blocks,
        "acceptance": {"required_ids": [block["id"] for block in blocks],
                       "criteria": ["Сохранить текст и код."]},
    }


class EditorialTypographyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.assets = verified_assets()
        cls.spec = brief()
        resolved = validate_spec(cls.spec, cls.assets, FONTS)
        cls.data = WordLayout(cls.spec, cls.assets, resolved).build()
        cls.parts = read_archive(cls.data)

    def test_native_styles_and_exact_editable_roles(self):
        document = check_docx(self.data, self.assets, spec=self.spec, available_fonts=FONTS)
        self.assertIn(CODE, text_paragraphs(document))
        styles = parse_xml(self.parts["word/styles.xml"])
        expected = [
            ("CoverTitle", "Manrope ExtraBold", 40, False, False),
            ("Heading1", "Manrope SemiBold", 27, False, False),
            ("Heading2", "Alumni Sans", 17, True, False),
            ("CoverSubtitle", "Alumni Sans", 17, False, False),
            ("Lead", "Literata", 15, True, True),
            ("CoverLead", "Literata", 15, True, True),
            ("Normal", "Golos Text", 11, False, False),
            ("Code", "JetBrains Mono", 10, False, False),
            ("HighlightPlainValue18", "Manrope ExtraBold", 18, False, False),
        ]
        for name, font, size, bold, italic in expected:
            with self.subTest(style=name):
                style = styles.find(f"{q('w:style')}[@{q('w:styleId')}='{name}']")
                run = style.find(q("w:rPr"))
                self.assertEqual(run.find(q("w:rFonts")).attrib,
                                 {q("w:" + key): font for key in ("ascii", "hAnsi", "eastAsia", "cs")})
                self.assertEqual(run.find(q("w:sz")).get(q("w:val")), str(size * 2))
                self.assertEqual(run.find(q("w:b")) is not None, bold)
                self.assertEqual(run.find(q("w:i")) is not None, italic)
        self.assertEqual(sum(paragraph_value(para, "pStyle") == "PracticeLine"
                             for para in document.iter(q("w:p"))), 3)

    def test_formatted_literal_keeps_one_highlight_and_exact_source(self):
        literal = '''f"Глубина {f'{value:.2f}'} {{мм}}"'''
        source = "label = " + literal + "\nprint(label)"
        runs = list(highlighted(source, stable_fstrings=True))
        self.assertEqual("".join(text for text, _ in runs), source)
        self.assertEqual([text for text, role in runs if role == "syntax_string"], [literal])

    def test_font_catalogue_roles_and_fallbacks(self):
        definitions = read_json(PACKAGE / "schemas/document.schema.json")["$defs"]
        ordinary = set(definitions["textFont"]["enum"])
        heading = set(definitions["headingFont"]["enum"])
        display = set(definitions["displayFont"]["enum"])
        mono = set(definitions["monoFont"]["enum"])
        self.assertEqual(heading - ordinary, DOCX_FONT_FALLBACKS.keys() - FONT_FALLBACKS.keys())
        self.assertEqual(display - heading, {"Arial Black"})
        self.assertLessEqual(DOCX_FONT_FALLBACKS.keys(), display | mono)
        self.assertLess(set(FONTS), DOCX_AVAILABLE_FONTS)
        spec = copy.deepcopy(self.spec)
        spec["design"]["tokens"]["typography"].update(display_weight="bold", heading_weight="bold")
        typography = validate_spec(spec, self.assets)["typography"]
        self.assertEqual(
            [typography[key] for key in ("display_font", "heading_font", "subheading_font",
                                         "lead_font", "lead_style", "body_font", "monospace_font")],
            ["Aptos", "Aptos", "Arial Narrow", "Georgia", "italic", "Calibri", "Consolas"],
        )
        self.assertEqual(font_substitutions(spec["design"], ())["Manrope"], "Arial")
        with self.assertRaisesRegex(ValueError, "Manrope ExtraBold"):
            validate_spec(self.spec, self.assets, ("Manrope", "Manrope SemiBold"))

    def test_invalid_editorial_selections(self):
        for group, key, value in (
            ("typography", "lead_font", "Onest"), ("typography", "lead_pt", 11),
            ("typography", "body_font", "Unbounded"), ("typography", "heading_font", "Arial"),
            ("typography", "display_weight", 800), ("typography", "body_weight", "semibold"),
            ("spacing", "code_bottom_padding_pt", 9),
        ):
            with self.subTest(key=key, value=value):
                spec = copy.deepcopy(self.spec)
                spec["design"]["tokens"][group][key] = value
                with self.assertRaises(ValueError):
                    validate_spec(spec, self.assets, FONTS)
        for index, key, value in ((4, "value_pt", 41), (5, "workspace_lines", 6)):
            with self.subTest(key=key, value=value):
                spec = copy.deepcopy(self.spec)
                spec["blocks"][index][key] = value
                with self.assertRaises(ValueError):
                    validate_spec(spec, self.assets, FONTS)
        with self.assertRaisesRegex(ValueError, "editorial typography"):
            validate_spec(self.spec | {"mode": "structured"}, self.assets, FONTS)

    def test_independent_validator_checks_native_typography_and_padding(self):
        for identity, tag, key, value in (
            ("CoverTitle", "rFonts", "hAnsi", "Arial"),
            ("Lead", "i", "val", "0"),
            ("Code", "bottom", "space", "1"),
            ("HighlightPlainValue18", "sz", "val", "32"),
            ("PracticeLine", "between", "sz", "5"),
        ):
            with self.subTest(style=identity, field=tag):
                styles = parse_xml(self.parts["word/styles.xml"])
                style = styles.find(f"{q('w:style')}[@{q('w:styleId')}='{identity}']")
                next(style.iter(q("w:" + tag))).set(q("w:" + key), value)
                changed = rewrite_package(self.data, {"word/styles.xml": ET.tostring(styles)})
                with self.assertRaises(ValueError):
                    check_docx(changed, self.assets, spec=self.spec, available_fonts=FONTS)

    def test_independent_validator_checks_role_assignments_and_workspace(self):
        for mutation in ("direct-font", "lead-role", "editable-blank-line"):
            with self.subTest(mutation=mutation):
                document = parse_xml(self.parts["word/document.xml"])
                if mutation == "direct-font":
                    run = next(document.iter(q("w:r")))
                    w("rFonts", w("rPr", run), ascii="Arial")
                elif mutation == "lead-role":
                    node = next(style for style in document.iter(q("w:pStyle"))
                                if style.get(q("w:val")) == "Lead")
                    node.set(q("w:val"), "Normal")
                else:
                    body = document.find(q("w:body"))
                    body.remove(next(para for para in body if paragraph_value(para, "pStyle") == "PracticeLine"))
                changed = rewrite_package(self.data, {"word/document.xml": ET.tostring(document)})
                with self.assertRaises(ValueError):
                    check_docx(changed, self.assets, spec=self.spec, available_fonts=FONTS)
