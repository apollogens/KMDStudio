import copy
import io
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile, ZipInfo

from test_kmdstudio import ROOT, SKILL

# isort: split
from guard import verified_assets
from pptx import build_pptx
from presentation_spec import validate_presentation
from review_pptx import check_pptx

NS = {
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "rel": "http://schemas.openxmlformats.org/package/2006/relationships",
}
SLIDE = "ppt/slides/slide1.xml"
SLIDE_RELS = "ppt/slides/_rels/slide1.xml.rels"
NOTES = "ppt/notesSlides/notesSlide1.xml"
NOTES_RELS = "ppt/notesSlides/_rels/notesSlide1.xml.rels"
NOTES_MASTER_RELS = "ppt/notesMasters/_rels/notesMaster1.xml.rels"
IMAGE = "ppt/media/arrow-right.png"
CODE = 'if count < 3:\n\tlabel = "берег & склон"  \n\n'
SPEAKER_NOTES = "Сверьте число перед показом.\n\n  Затем обсудите результат. "


def presentation_brief():
    items = [
        {"id": "panel", "kind": "rect", "box": [30, 20, 570, 65],
         "fill": "surface", "layer": True},
        {"id": "title-one", "kind": "title", "box": [40, 25, 540, 52],
         "text": "Сравнение участков"},
        {"id": "code-one", "kind": "code", "box": [40, 95, 440, 115], "text": CODE},
        {"id": "arrow", "kind": "line", "box": [510, 105, 75, 20],
         "color": "accent", "arrow": True, "flip": True},
        {"id": "evidence", "kind": "table", "box": [40, 230, 440, 130],
         "headers": ["Участок", "Площадь, м²"], "rows": [["Север", "1,20"], ["Юг", "2,40"]]},
        {"id": "direction", "kind": "image", "box": [510, 200, 72, 90],
         "asset": "arrow-right", "alt": "Стрелка направлена вправо", "crop": [10000, 0, 10000, 0]},
    ]
    return {
        "format": "pptx", "title": "Отчёт об участках", "language": "ru-RU",
        "mode": "hybrid", "audience": "reading", "design": {"profile": "technical-modern"},
        "slides": [
            {"id": "first", "items": items, "notes": SPEAKER_NOTES},
            {"id": "second", "items": [
                {"id": "title-two", "kind": "title", "box": [40, 25, 540, 52],
                 "text": "Следующая проверка"},
                {"id": "next-action", "kind": "text", "box": [40, 95, 440, 55],
                 "text": "Сверить с журналом."},
            ]},
        ],
        "acceptance": {"required_ids": ["first", "title-one", "code-one", "evidence",
                                        "direction", "second", "next-action"]},
    }


def paragraphs(body):
    return ["".join(part.text or "" for part in paragraph.findall(".//a:t", NS))
            for paragraph in body.findall("a:p", NS)]


def replace_once(data, before, after):
    if data.count(before) != 1:
        raise AssertionError(f"Mutation must select exactly one location: {before!r}")
    return data.replace(before, after, 1)


def rewrite_presentation(data, path, rewrite, *, extra=None):
    output = io.BytesIO()
    with ZipFile(io.BytesIO(data)) as original, ZipFile(output, "w") as changed:
        for name in original.namelist():
            payload = original.read(name)
            changed.writestr(ZipInfo(name), rewrite(payload) if name == path else payload)
        if extra:
            name, payload = extra
            changed.writestr(ZipInfo(name), payload)
    return output.getvalue()


class PresentationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.assets = verified_assets()
        cls.spec = presentation_brief()
        cls.design = validate_presentation(cls.spec, cls.assets)
        cls.output = build_pptx(cls.spec, cls.assets, cls.design)

    def test_editable_native_content_and_approved_image(self):
        check_pptx(self.output, self.spec, self.assets, self.design)
        with ZipFile(io.BytesIO(self.output)) as archive:
            slide = ET.fromstring(archive.read(SLIDE))
            self.assertEqual(slide.find("p:cSld", NS).get("name"), "first")
            tree = slide.find("p:cSld/p:spTree", NS)
            items = list(tree)[2:]
            names = [item.find(".//p:cNvPr", NS) for item in items]
            self.assertEqual([item.get("name") for item in names],
                             [item["id"] for item in self.spec["slides"][0]["items"]])
            self.assertEqual([item.get("id") for item in names], ["2", "3", "4", "5", "6", "7"])
            _, title, code, connector, frame, picture = items
            self.assertEqual(title.find(".//p:ph", NS).get("type"), "title")
            self.assertEqual(paragraphs(title.find("p:txBody", NS)), ["Сравнение участков"])
            self.assertEqual(paragraphs(code.find("p:txBody", NS)), CODE.split("\n"))
            self.assertEqual(code.find(".//a:rPr", NS).get("lang"), "ru-RU")
            self.assertEqual(connector.tag, f'{{{NS["p"]}}}cxnSp')
            self.assertEqual(connector.find(".//a:tailEnd", NS).get("type"), "triangle")
            table = frame.find(".//a:tbl", NS)
            self.assertEqual(table.find("a:tblPr", NS).get("firstRow"), "1")
            self.assertEqual([[paragraphs(cell.find("a:txBody", NS))[0]
                               for cell in row.findall("a:tc", NS)]
                              for row in table.findall("a:tr", NS)],
                             [["Участок", "Площадь, м²"], ["Север", "1,20"], ["Юг", "2,40"]])
            self.assertEqual(picture.find(".//p:cNvPr", NS).get("descr"),
                             "Стрелка направлена вправо")
            self.assertEqual(picture.find(".//a:srcRect", NS).attrib,
                             {"l": "10000", "t": "0", "r": "10000", "b": "0"})
            self.assertEqual(archive.read(IMAGE), self.assets["arrow-right"])
            self.assertNotIn("ppt/media/code-xml.png", archive.namelist())
            notes = ET.fromstring(archive.read(NOTES))
            self.assertEqual(paragraphs(notes.find(".//p:txBody", NS)), SPEAKER_NOTES.split("\n"))
            self.assertNotIn("ppt/notesSlides/notesSlide2.xml", archive.namelist())
            self.assertNotIn(SPEAKER_NOTES.split("\n")[0].encode(), archive.read(SLIDE))
            note_theme = ET.fromstring(archive.read(NOTES_MASTER_RELS))
            self.assertEqual(note_theme[0].get("Target"), "../theme/theme2.xml")
            self.assertIn("ppt/theme/theme2.xml", archive.namelist())
            self.assertIn("ppt/presProps.xml", archive.namelist())

    def test_schema_and_semantic_limits(self):
        scenarios = (
            ("unknown field", lambda spec, items: spec.update(import_template="local.pptx")),
            ("viewing mode", lambda spec, items: spec.update(audience="unknown")),
            ("canvas size", lambda spec, items: spec.update(size=[320, 540])),
            ("too many slides", lambda spec, items: spec["slides"].extend([spec["slides"][0]] * 23)),
            ("too many items", lambda spec, items: items.extend([items[0]] * 31)),
            ("duplicate ID", lambda spec, items: items[2].update(id="title-one")),
            ("required ID", lambda spec, items: spec["acceptance"]["required_ids"].append("absent")),
            ("title order", lambda spec, items: items.insert(0, items.pop(2))),
            ("off-canvas", lambda spec, items: items[2].update(box=[620, 420, 400, 200])),
            ("unapproved overlap", lambda spec, items: items[2].update(box=[45, 25, 420, 115])),
            ("line inset", lambda spec, items: items[3].update(box=[0, 380, 40, 20])),
            ("text height", lambda spec, items: items[2].update(box=[40, 95, 440, 40])),
            ("code line width", lambda spec, items: items[2].update(text="text" * 100)),
            ("contrast", lambda spec, items: items[2].update(color="background")),
            ("unknown image", lambda spec, items: items[5].update(asset="unapproved")),
            ("distorted crop", lambda spec, items: items[5].update(crop=[0, 0, 0, 0])),
            ("excessive crop", lambda spec, items: items[5].update(crop=[50000, 0, 50000, 0])),
            ("ragged table", lambda spec, items: items[4]["rows"].append(["Запад", "3", "extra"])),
        )
        for name, change in scenarios:
            with self.subTest(name=name), self.assertRaises(ValueError):
                spec = copy.deepcopy(self.spec)
                change(spec, spec["slides"][0]["items"])
                validate_presentation(spec, self.assets)

    def test_independent_review_rejects_altered_generated_parts(self):
        mutations = (
            ("external relationship", SLIDE_RELS, b'Target="../media/arrow-right.png"',
             b'Target="https://example.invalid/image.png" TargetMode="External"'),
            ("notes ownership", NOTES_RELS, b'Target="../slides/slide1.xml"',
             b'Target="../slides/slide2.xml"'),
            ("shared notes theme", NOTES_MASTER_RELS, b'Target="../theme/theme2.xml"',
             b'Target="../theme/theme1.xml"'),
            ("different asset bytes", IMAGE, self.assets["arrow-right"], self.assets["code-xml"]),
            ("unsafe geometry", SLIDE, b'x="508000" y="1206500"', b'x="999999999" y="1206500"'),
            ("hidden object", SLIDE, b'name="code-one"', b'name="code-one" hidden="1"'),
            ("hidden slide", SLIDE, b'<p:sld ', b'<p:sld show="0" '),
            ("substituted code", SLIDE, b'if count &lt; 3:', b'if count &lt; 4:'),
            ("substituted value", SLIDE, b'>2,40<', b'>2,41<'),
            ("substituted notes", NOTES, "Сверьте число".encode(), "Сверьте дату".encode()),
        )
        for name, path, before, after in mutations:
            with self.subTest(name=name):
                with ZipFile(io.BytesIO(self.output)) as archive:
                    changed = replace_once(archive.read(path), before, after)
                output = rewrite_presentation(self.output, path, lambda _: changed)
                with self.assertRaises(ValueError):
                    check_pptx(output, self.spec, self.assets, self.design)

        output = rewrite_presentation(self.output, None, None,
                                      extra=("ppt/embeddings/sample.bin", b"fixture"))
        with self.assertRaises(ValueError):
            check_pptx(output, self.spec, self.assets, self.design)

    def test_cli_copied_skill_without_site_packages_and_no_overwrite(self):
        with tempfile.TemporaryDirectory(dir=ROOT / "artifacts") as tmp:
            root = Path(tmp)
            skill_copy = root / "skill"
            shutil.copytree(SKILL, skill_copy, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
            (root / "brief.json").write_text(json.dumps(self.spec, ensure_ascii=False),
                                            encoding="utf-8")
            command = [sys.executable, "-E", "-s", "-S", "-B", str(skill_copy / "scripts/generate.py"),
                       "--root", tmp, "--spec", "brief.json", "--format", "pptx",
                       "--output", "review.pptx"]
            result = subprocess.run(command, cwd=root, capture_output=True, timeout=15, check=False)
            self.assertEqual(result.returncode, 0, result.stderr)
            output = root / "review.pptx"
            original = output.read_bytes()
            check_pptx(original, self.spec, self.assets, self.design)
            result = subprocess.run(command, cwd=root, capture_output=True, timeout=15, check=False)
            self.assertNotEqual(result.returncode, 0, result.stdout)
            self.assertEqual(output.read_bytes(), original)
            self.assertEqual(list(root.glob(".kmd-*.tmp")), [])
