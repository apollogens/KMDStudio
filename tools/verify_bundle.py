"""Build or inspect the portable skill and exercise its CLI from an isolated directory."""

import argparse
import copy
import hashlib
import json
import re
import shutil
import stat
import struct
import subprocess
import sys
import tempfile
import time
import tomllib
import xml.etree.ElementTree as ET
from collections import Counter
from decimal import Decimal
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SKILL_PARENT = ROOT / "skills"
SKILL = SKILL_PARENT / "kmdstudio"
BENCHMARKS = Path("examples/benchmarks")
VISUAL = BENCHMARKS / "visual-intelligence"
MANIFEST = VISUAL / "assets/study-vessel.json"
MANIFEST_SHA256 = "88404121fb734716791c3b328036b4a954fada5e7e6880eda91fce828d7057cf"
PREVIOUS = ROOT / "artifacts/v0.2.0/kmdstudio-0.2.0.zip"
PREVIOUS_HASH = "c42e8fd52f4ecafd7a040f1c09126f786628685f2cc80b14cb95fe37a450eb8b"
REFERENCE_BASELINE = ROOT / "artifacts/v0.3.0rc1/kmdstudio-0.3.0rc1.zip"
REFERENCE_BASELINE_HASH = "56415c7c743ae3b572365a1c802a88da60cc867f7b6989a80cc8d075cc5c90ef"
STRUCTURED_BASELINES = {
    "0.5.0rc1": "53ca34e50ca90ee401a8a856220abb5a0c317a21f31582d9348c68691f4455b9",
    "0.6.0rc1": "0f273897e96de60528dbe31e0ee46137b267cc75df77bbfb79f1bc1e708be98c",
    "0.7.0rc1": "e0dec2dba3c4cfd0db41fea8395bded6289a0aa6866ea86241073c2fcb1f8092",
}
NETWORK = BENCHMARKS / "networking"
NETWORK_MANIFEST = NETWORK / "assets/manifest.json"
NETWORK_MANIFEST_HASH = "e5a5a91d55b33946e0be0965f910577dc21495315a727edd9d5d9399a15ee920"
CREATIVE = BENCHMARKS / "creative"
CREATIVE_MANIFEST = CREATIVE / "assets/manifest.json"
CREATIVE_MANIFEST_HASH = "754b9b648552f01659071528a43abffcbdfe775b6b48f6c164fd6fec853fee6f"
QUALITY = BENCHMARKS / "quality"
QUALITY_ARTIFACTS = Path("artifacts/v0.6.0rc1")
KNOWLEDGE = BENCHMARKS / "design-knowledge"
KNOWLEDGE_ARTIFACTS = Path("artifacts/v0.7.0rc1")
KNOWLEDGE_MANIFEST = KNOWLEDGE / "assets/manifest.json"
KNOWLEDGE_MANIFEST_HASH = "2a765a55978a9940ec41e1085a61ceadd187b3269ab5ba896d7fe862c07995fc"
KNOWLEDGE_SOURCE_HASH = "944c5c47256b298e4f83960195117cc206dfb327e8617cd3d1d19f102db7f425"
EXCELLENCE = BENCHMARKS / "document-excellence"
EXCELLENCE_ARTIFACTS = ROOT / "artifacts/document-excellence"
EXCELLENCE_ASSETS = {
    "cooler-route": (CREATIVE_MANIFEST, CREATIVE_MANIFEST_HASH),
    "edge-of-the-water": (KNOWLEDGE_MANIFEST, KNOWLEDGE_MANIFEST_HASH),
    "python-classes": (EXCELLENCE / "assets/manifest.json",
                       "5281569f49c0a3299e3d34f93ad97a806433a8b22e79e0085d530ee1c0fa2482"),
    "reading-room-booking": None,
}
EXCELLENCE_SOURCES = {
    "cooler-route": "9388fd7525753150c39d49b26f0890204195ec094f94534e3033cedd79c5ac0e",
    "edge-of-the-water": "ef74c765983a7d146ef029665b011b6debf648e00a0953f481eaad58866dec1f",
    "python-classes": "dd1c171ca0561c30e8f666f85652a66082200a68e55a52bf6452039d9bcb18a8",
    "reading-room-booking": "12d7725864fa910028005af273c8503deba4ea25f7d195fb83886472dc6cf92f",
}
EDITORIAL = BENCHMARKS / "document-excellence-ii"
EDITORIAL_ARTIFACTS = ROOT / "artifacts/document-excellence-ii"
EDITORIAL_BASELINE_HASH = "49b1c57c3db961e1a8d68e768d061086f133a6a7044d252ce7fbd234153dac99"
EDITORIAL_SOURCE_HASHES = {
    "cooler-route": "dabf28587aacae3689e9dc4007034d7054bf32b37cafbf992a7b6836a973cd40",
    "edge-of-the-water": "e12c6bdd189284d14c4ab08ce185dfd7fbc6589168c87b354852344dbeafe623",
    "python-classes": "0b02d93df00ad2a2823bc9fd080ac3eb8ec8705ce833b1068aa61f9297843925",
    "reading-room-booking": "6bbb4a0087f189ed73c21b152b14a8fd8028b3b943206e2c94898a3609273fac",
    "radio-archive": "a8907a7ef59327fb45d0156df85fc1c536adf14b45c82c127b80c404bcf33e38",
}
EDITORIAL_EDITIONS = {
    "isolation/edge-of-the-water": ("Cormorant Garamond", "Literata"),
    "isolation/reading-room-booking": ("Manrope",),
    "integrated/cooler-route": ("Manrope", "Manrope SemiBold", "Manrope ExtraBold", "Literata"),
    "integrated/edge-of-the-water": ("Cormorant Garamond", "Literata"),
    "integrated/python-classes": ("Alumni Sans", "Golos Text", "JetBrains Mono"),
    "integrated/radio-archive": ("Unbounded", "Golos Text"),
    "portable/cooler-route": (),
    "specimens/editorial-roles": ("Manrope", "Manrope SemiBold", "Manrope ExtraBold", "Literata",
                                  "JetBrains Mono"),
}
SHOWCASE = Path("examples/showcase")
SHOWCASE_ARTIFACTS = ROOT / "artifacts/showcase"
# Each pair pins the frozen source and the baseline's ordered native text, alt text and art.
SHOWCASE_CONTENT = {
    "a-doorway-in-the-rain": (
        "bf94bba8c523cb6dd8b3b271804c543a9f552a49290641cd4459712b560bdace",
        "95afba08f3aa041a730b1471abe45490d36ca8d6aaa278a216f2662b9d3d6ee9",
    ),
    "contour-reading": (
        "15364350de72797674472638d0c65f956ec0baaf5439905bec10b162a8f91fff",
        "df52b073dedc5942d85ccbe7c37405ae5c20c4fb92239a892cfdfd4497567854",
    ),
    "last-mile-handoff": (
        "af483b8e4b751a13313913aff78b3dc222dde37b27e435ac3a20756650d92cfa",
        "2cffec974ffc3fa95e14de9d343cb85c0a553fa333280a122c450edc72c3482d",
    ),
    "saturday-repair-table": (
        "58faf5c175dee75132bb2a19276b13cca8e176cf1358650f0df69bf81e890683",
        "08ea6cdd15c147162cf49efde080500515693811193f87f34aa381d10b98af6b",
    ),
}
SHOWCASE_MANIFESTS = {
    "a-doorway-in-the-rain": "332599cca82531c2a272329e818ebc46883c5e14778157a0c2e966dfbfad33d9",
    "contour-reading": "e6e1882c1a8d28310d01efcbb99938cafa931e14e6bcb2b540c28bcf18ec1581",
}
SHOWCASE_EDITIONS = {
    "a-doorway-in-the-rain": (6, ("Cormorant Garamond", "Golos Text", "Literata")),
    "a-doorway-in-the-rain-portable": (6, ()),
    "contour-reading": (6, ("Alumni Sans", "Golos Text")),
    "last-mile-handoff": (4, ("Manrope", "Manrope SemiBold", "Manrope ExtraBold", "Literata")),
    "saturday-repair-table": (2, ("Manrope",)),
}
PRESENTATIONS = BENCHMARKS / "presentations"
PRESENTATION_NAMES = ("web-request", "edge-gallery", "edge-study", "refill-pilot")
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
WP = "{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}"
P = "{http://schemas.openxmlformats.org/presentationml/2006/main}"
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def skill_files():
    result = {}
    for path in sorted(SKILL.rglob("*")):
        relative = path.relative_to(SKILL_PARENT)
        if "__pycache__" in relative.parts or path.suffix == ".pyc":
            continue
        info = path.lstat()
        require(not path.is_symlink() and not getattr(info, "st_file_attributes", 0) & 0x400,
                f"linked skill member {relative}")
        if stat.S_ISDIR(info.st_mode):
            continue
        require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1, f"unsafe skill file {relative}")
        result[relative.as_posix()] = path.read_bytes()
    return result


def build_bundle(destination, files):
    with ZipFile(destination, "x") as package:
        for name, data in files.items():
            entry = ZipInfo(name)
            entry.create_system = 0
            package.writestr(entry, data, compress_type=ZIP_DEFLATED)


def unpack(archive, files, directory):
    with ZipFile(archive) as package:
        names = package.namelist()
        require(len(names) == len(files) and set(names) == files.keys(),
                "skill archive paths differ from canonical files")
        require(all(entry.file_size == len(files[entry.filename]) for entry in package.infolist()),
                "skill archive expanded sizes differ from canonical files")
        require(package.testzip() is None, "skill archive CRC mismatch")
        for name in names:
            content = package.read(name)
            require(content == files[name], f"skill archive bytes differ for {name}")
            target = directory / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(content)


def parts(docx):
    with ZipFile(docx) as package:
        require(len(package.namelist()) == len(set(package.namelist())),
                "OOXML archive has duplicate entries")
        require(package.testzip() is None, "OOXML archive CRC mismatch")
        return {name: package.read(name) for name in package.namelist()}


def native_text(node):
    pieces = []
    for item in node.iter():
        if item.tag == W + "t":
            pieces.append(item.text or "")
        elif item.tag == W + "tab":
            pieces.append("\t")
        elif item.tag == W + "br":
            pieces.append("\n")
    return "".join(pieces)


def verify_output(path, fixture, brief, directory):
    docx = parts(path)
    for name, data in docx.items():
        require("vba" not in name.casefold() and "embeddings/" not in name,
                f"unexpected executable or embedded object in {name}")
        if name.endswith(".rels"):
            require(all("TargetMode" not in rel.attrib for rel in ET.fromstring(data)),
                    f"external relationship in {name}")
    document = ET.fromstring(docx["word/document.xml"])
    paragraphs = [native_text(p) for p in document.iter(W + "p")]
    bookmarks = {node.get(W + "name") for node in document.iter(W + "bookmarkStart")}
    require(brief["title"] in paragraphs, "main title is missing or noneditable")
    for block_id in brief["acceptance"]["required_ids"]:
        require("kmd_" + block_id.replace("-", "_") in bookmarks,
                f"missing required block {block_id}")
    for block in brief["blocks"]:
        if block["kind"] == "code":
            require(block["text"] in paragraphs, "editable code differs from the source")
    if fixture.stem == "dispatch-readiness":
        tables = list(document.iter(W + "tbl"))
        require(len(tables) == 2, "expected two native tables")
        rows = []
        expected = [block for block in brief["blocks"] if block["kind"] == "table"]
        for table, block in zip(tables, expected):
            header, *body = table.findall(W + "tr")
            require(header.find(f"{W}trPr/{W}tblHeader") is not None, "missing repeating header")
            require([native_text(cell) for cell in header.findall(W + "tc")] == block["headers"],
                    "table headers differ from the source")
            cells = [[native_text(cell) for cell in row.findall(W + "tc")] for row in body]
            require(cells == block["rows"], "editable ledger rows differ from the source")
            rows.extend(cells)
        require(len(rows) == 32 and sum(int(row[2]) for row in rows) == 1725
                and sum(int(row[3]) for row in rows) == 1699
                and sum(row[4] == "Review" for row in rows) == 5, "ledger totals differ")
    if fixture.stem == "reading-the-surface":
        figure = next(block for block in brief["blocks"] if block["kind"] == "figure")
        asset = json.loads((directory / MANIFEST).read_bytes())[figure["asset"]]
        pictures = list(document.iter(WP + "docPr"))
        require(len(pictures) == 1 and pictures[0].get("descr") == figure["alt"],
                "Word drawing lacks the exact description")
        require(figure["caption"] in paragraphs, "caption is missing or noneditable")
        require(hashlib.sha256(docx["word/media/image1.png"]).hexdigest() == asset["sha256"],
                "embedded photo does not match the reviewed asset")


def compare_structured(directory, fixture, output, *manifest_args):
    current = output.read_bytes()
    for version in STRUCTURED_BASELINES:
        baseline = directory / f"structured-{version}"
        historical = baseline / output.name
        subprocess.run(
            [sys.executable, "-E", "-s", "-S", "-B", str(baseline / "kmdstudio/scripts/generate.py"),
             "--root", str(directory), "--spec", fixture.as_posix(),
             "--output", historical.relative_to(directory).as_posix(), *manifest_args],
            cwd=directory.parent, check=True, capture_output=True, timeout=30,
        )
        require(current == historical.read_bytes(), f"{version} regression in {fixture}")


def verify_cli(directory):
    shutil.copytree(ROOT / BENCHMARKS, directory / BENCHMARKS)
    require(hashlib.sha256(PREVIOUS.read_bytes()).hexdigest() == PREVIOUS_HASH,
            "baseline skill archive differs from the recorded hash")
    baseline = directory / "previous"
    with ZipFile(PREVIOUS) as previous:
        previous.extractall(baseline)
    for version, digest in STRUCTURED_BASELINES.items():
        archive = ROOT / f"artifacts/v{version}/kmdstudio-{version}.zip"
        require(hashlib.sha256(archive.read_bytes()).hexdigest() == digest,
                f"{version} archive differs from its recorded hash")
        with ZipFile(archive) as reference:
            reference.extractall(directory / f"structured-{version}")
    fixtures = [
        path.relative_to(directory) for path in sorted((directory / BENCHMARKS).glob("*.json"))
    ]
    fixtures.extend(path.relative_to(directory) for path in sorted((directory / VISUAL).glob("*.json")))
    require(len(fixtures) == 6, "expected three regression and three candidate benchmarks")
    manifest_args = ["--asset-manifest", MANIFEST.as_posix(),
                     "--asset-manifest-sha256", MANIFEST_SHA256]
    python = [sys.executable, "-E", "-s", "-S", "-B"]
    for index, fixture in enumerate(fixtures):
        output = directory / (fixture.stem + ".docx")
        brief_args = ["--root", str(directory), "--spec", fixture.as_posix()]
        args = [*python, str(directory / "kmdstudio/scripts/generate.py"), *brief_args,
                "--output", output.name]
        if fixture.stem == "reading-the-surface":
            failed = subprocess.run(args, cwd=directory.parent, capture_output=True,
                                    check=False, timeout=30)
            require(failed.returncode == 2 and not output.exists(),
                    "unapproved illustration was accepted")
            args.extend(manifest_args)
        started = time.perf_counter()
        result = subprocess.run(args, cwd=directory if index % 2 else directory.parent,
                                capture_output=True, check=False, timeout=30)
        require(result.returncode == 0,
                f"CLI failed for {fixture}: {result.stderr.decode('utf-8', errors='replace')}")
        elapsed = time.perf_counter() - started
        verify_output(output, fixture, json.loads((directory / fixture).read_bytes()), directory)
        if fixture.parent == BENCHMARKS:
            historical = baseline / output.name
            subprocess.run(
                [*python, str(baseline / "kmdstudio/scripts/generate.py"), *brief_args,
                 "--output", historical.relative_to(directory).as_posix()],
                cwd=directory.parent, check=True, capture_output=True, timeout=30,
            )
            require(parts(output) == parts(historical), "existing benchmark changed")
        compare_structured(directory, fixture, output,
                           *(manifest_args if fixture.stem == "reading-the-surface" else []))
        print(f"{output.name} {output.stat().st_size} bytes {elapsed * 1000:.0f} ms, "
              "0.5.0rc1 through 0.7.0rc1 exact PASS")


def compatible_brief(source):
    """Keep the source in order using features in the 0.3.0rc1 package."""
    brief = copy.deepcopy(source)
    del brief["layout"]
    blocks = []
    for block in brief["blocks"]:
        block.pop("keep_lines", None)
        block.pop("keep_rows", None)
        if "side_text" in block:
            blocks.append({"id": block["id"] + "-copy", "kind": "paragraph",
                           "text": block.pop("side_text")})
        image = block.pop("illustration", None)
        blocks.append(block)
        if image:
            blocks.append({"id": "cover-art", "kind": "figure", **image})
    brief["blocks"] = blocks
    return brief


def verify_networking(directory, destination=None):
    fixture = NETWORK / "networking.json"
    source = json.loads((directory / fixture).read_bytes())
    reference = json.loads((directory / NETWORK / "reference-analysis.json").read_bytes())
    application = reference["application"]
    require(all(source["design"]["tokens"][key] == application[key] for key in
                ("colors", "typography", "spacing", "composition"))
            and source["layout"] == application["layout"], "reference mapping diverges from the brief")
    images = [source["blocks"][0]["illustration"],
              next(block for block in source["blocks"] if "side_text" in block)]
    require([image["asset"] for image in images] == list(application["image_slots"].values()),
            "reference image slots diverge from the brief")
    require(hashlib.sha256(REFERENCE_BASELINE.read_bytes()).hexdigest() == REFERENCE_BASELINE_HASH,
            "0.3.0rc1 archive differs from its recorded hash")
    baseline = directory / "baseline-v030"
    with ZipFile(REFERENCE_BASELINE) as package:
        package.extractall(baseline)
    compatible = fixture.with_name("baseline-brief.json")
    (directory / compatible).write_bytes(json.dumps(compatible_brief(source)).encode())
    selected = []
    for name, skill, brief_path in (
        ("networking", directory, fixture),
        ("networking-v0.3.0rc1", baseline, compatible),
    ):
        output = directory / f"{name}.docx"
        start = time.perf_counter()
        subprocess.run(
            [sys.executable, "-E", "-s", "-S", "-B", str(skill / "kmdstudio/scripts/generate.py"),
             "--root", str(directory), "--spec", brief_path.as_posix(), "--output", output.name,
             "--asset-manifest", NETWORK_MANIFEST.as_posix(),
             "--asset-manifest-sha256", NETWORK_MANIFEST_HASH],
            cwd=directory.parent, check=True, capture_output=True, timeout=30,
        )
        duration = (time.perf_counter() - start) * 1000
        verify_output(output, fixture, source, directory)
        package = parts(output)
        document = ET.fromstring(package["word/document.xml"])
        style_tree = ET.fromstring(package["word/styles.xml"])
        styles = {style.get(W + "styleId"): style for style in style_tree.findall(W + "style")}
        for style, tag, value in (
            ("CoverTitle", "color", application["colors"]["primary"]),
            ("Heading2", "color", application["colors"]["accent"]),
            ("Normal", "sz", str(application["typography"]["body_pt"] * 2)),
        ):
            run_style = styles[style].find(f"{W}rPr/{W}{tag}")
            require(run_style.get(W + "val") == value, "reference KDL style was not materialized")
        props = list(document.iter(WP + "docPr"))
        require([prop.get("descr") for prop in props] == [image["alt"] for image in images],
                "networking alternative text differs from the brief")
        manifest = json.loads((directory / NETWORK_MANIFEST).read_bytes())
        for index, image in enumerate(images, 1):
            require(hashlib.sha256(package[f"word/media/image{index}.png"]).hexdigest()
                    == manifest[image["asset"]]["sha256"], "networking artwork differs")
        tables = list(document.iter(W + "tbl"))
        data = [list(table.iter(W + "tr")) for table in tables]
        data = [rows for rows in data if len(rows) > 1]
        table_briefs = [block for block in source["blocks"] if block["kind"] == "table"]
        require(len(data) == len(table_briefs), "networking data table count differs")
        for rows, block in zip(data, table_briefs, strict=True):
            require(rows[0].find(f"{W}trPr/{W}tblHeader") is not None and
                    [[native_text(cell) for cell in row.findall(W + "tc")] for row in rows]
                    == [block["headers"], *block["rows"]], "networking data table differs")
        selected.append((output, document, tables))
        print(f"{output.name} {output.stat().st_size} bytes {duration:.0f} ms PASS")

    (_, candidate, tables), (_, previous, previous_tables) = selected
    for document, counts in ((candidate, (3, 1)), (previous, (1, 0))):
        require((len(list(document.iter(W + "sectPr"))), len(list(document.iter(W + "cols"))))
                == counts, "networking section profile differs")
    require(len(tables) == len(previous_tables) + 1, "missing text-and-figure row")
    require([value for p in candidate.iter(W + "p") if (value := native_text(p)) and value != "\n"] ==
            [value for p in previous.iter(W + "p") if (value := native_text(p)) and value != "\n"],
            "candidate and comparison differ in native text order")
    if destination is not None:
        for output, _, _ in selected:
            with (destination / output.name).open("xb") as target:
                target.write(output.read_bytes())
    compare_structured(directory, fixture, selected[0][0], "--asset-manifest",
                       NETWORK_MANIFEST.as_posix(), "--asset-manifest-sha256", NETWORK_MANIFEST_HASH)
    print("networking.docx 0.5.0rc1 and 0.6.0rc1 exact PASS")


def verify_creative(directory, destination=None):
    fixtures = sorted((directory / CREATIVE).glob("*.json"))
    require(len(fixtures) == 5, "expected five editorial comparison artifacts")
    manifest = json.loads((directory / CREATIVE_MANIFEST).read_bytes())
    documents = {}
    for path in fixtures:
        fixture = path.relative_to(directory)
        brief = json.loads(path.read_bytes())
        output = directory / (fixture.stem + ".docx")
        subprocess.run(
            [sys.executable, "-E", "-s", "-S", "-B", str(directory / "kmdstudio/scripts/generate.py"),
             "--root", str(directory), "--spec", fixture.as_posix(), "--output", output.name,
             "--asset-manifest", CREATIVE_MANIFEST.as_posix(), "--asset-manifest-sha256",
             CREATIVE_MANIFEST_HASH], cwd=directory.parent, check=True, capture_output=True, timeout=30,
        )
        verify_output(output, fixture, brief, directory)
        package = parts(output)
        document = ET.fromstring(package["word/document.xml"])
        drawings = list(document.iter(WP + "docPr"))
        artwork = ([brief["blocks"][0]["illustration"]] if "illustration" in brief["blocks"][0]
                   else []) + [block for block in brief["blocks"] if block["kind"] == "figure"]
        require([drawing.get("descr") for drawing in drawings] == [image["alt"] for image in artwork],
                "editorial alternative text differs")
        for index, asset in enumerate(artwork, 1):
            require(hashlib.sha256(package[f"word/media/image{index}.png"]).hexdigest()
                    == manifest[asset["asset"]]["sha256"], "editorial image differs")
        data_rows = [table.findall(W + "tr") for table in document.iter(W + "tbl")]
        data_rows = [rows for rows in data_rows if len(rows) > 1]
        table_briefs = [block for block in brief["blocks"] if block["kind"] == "table"]
        values = []
        for rows, block in zip(data_rows, table_briefs, strict=True):
            require(rows[0].find(f"{W}trPr/{W}tblHeader") is not None, "missing repeating header")
            result = [[native_text(cell) for cell in row.findall(W + "tc")] for row in rows]
            require(result == [block["headers"], *block["rows"]], "editorial table content differs")
            values.append(result)
        documents[fixture.stem] = document, package, values
        if destination is not None:
            with (destination / output.name).open("xb") as target:
                target.write(output.read_bytes())
        print(f"{output.name} {output.stat().st_size} bytes PASS")

    editorial, editorial_parts, routes = documents["cooler-route-editorial"]
    structured, structured_parts, _ = documents["cooler-route-structured"]
    texts = [[text for para in doc.iter(W + "p") if (text := native_text(para)) not in {"", "\n"}]
             for doc in (editorial, structured)]
    require(texts[0] == texts[1] and all(editorial_parts[name] == structured_parts[name]
                                        for name in editorial_parts if name.startswith("word/media/")),
            "same-content editions diverged")
    require(len(list(editorial.iter(W + "tbl"))) == 3 and len(list(structured.iter(W + "tbl"))) == 1
            and editorial_parts["word/styles.xml"] != structured_parts["word/styles.xml"],
            "same-content layout or typography did not change")
    for column in (1, 2, 3):
        require(sum(Decimal(row[column]) for row in routes[0][1:-1]) == Decimal(routes[0][-1][column]),
                "walking report totals differ")
    fees = documents["fieldwork-agreement"][2][0]
    require(sum(Decimal(row[1].replace(",", "")) for row in fees[1:-1])
            == Decimal(fees[-1][1].replace(",", "")) == Decimal("1800.00"), "incorrect synthetic fee total")
    authors, books, results = documents["relational-databases"][2]
    require([[author[1], book[1]] for book in books[1:] for author in authors[1:] if author[0] == book[2]]
            == results[1:], "relational lesson result differs from its source rows")
    require(documents["night-relay"][2][0][3] == ["00:28", "Both", "Silent pause for four seconds."],
            "timed silence differs from the performance score")
    print("same content, route/fee totals, lesson joins and score cue PASS")


def verify_quality(directory, destination=None):
    for folder in (Path("artifacts/v0.5.0rc1"), QUALITY_ARTIFACTS):
        (directory / folder).mkdir(parents=True, exist_ok=True)
        for path in (ROOT / folder).glob("*.docx"):
            shutil.copyfile(path, directory / folder / path.name)
    fixtures = sorted((directory / QUALITY).glob("*.json"))
    fixtures += sorted((directory / QUALITY / "intermediate").glob("*.json"))
    require(len(fixtures) == 7, "expected seven retained quality benchmark stages")
    python = [sys.executable, "-E", "-s", "-S", "-B"]
    scripts = directory / "kmdstudio/scripts"
    for fixture in fixtures:
        output = directory / (fixture.stem + ".docx")
        subprocess.run(
            [*python, str(scripts / "generate.py"), "--root", str(directory),
             "--spec", fixture.relative_to(directory).as_posix(), "--output", output.name,
             "--asset-manifest", CREATIVE_MANIFEST.as_posix(), "--asset-manifest-sha256",
             CREATIVE_MANIFEST_HASH], cwd=directory.parent, check=True, capture_output=True, timeout=30,
        )
        verify_output(output, fixture, json.loads(fixture.read_bytes()), directory)
        require(parts(output) == parts(directory / QUALITY_ARTIFACTS / output.name),
                f"regenerated quality benchmark differs from retained OOXML: {output.name}")
        if destination is not None:
            with (destination / output.name).open("xb") as target:
                target.write(output.read_bytes())
        print(f"{output.name} {output.stat().st_size} bytes, retained OOXML PASS")
    records = sorted((directory / QUALITY / "records").glob("*.json"))
    require(len(records) == 4, "expected four bounded correction records")
    for path in records:
        subprocess.run([*python, str(scripts / "review_quality.py"), "--root", str(directory),
                        "--record", path.relative_to(directory).as_posix()],
                       cwd=directory.parent, check=True, capture_output=True, timeout=30)
    print("four correction records and retained source text, alt text, and image bytes PASS")


def source_signature(package):
    document = ET.fromstring(package["word/document.xml"])
    text = [value for node in document.iter(W + "p") if (value := native_text(node)) not in {"", "\n"}]
    alt = [node.get("descr") for node in document.iter(WP + "docPr")]
    images = {name: hashlib.sha256(data).hexdigest() for name, data in package.items()
              if name.startswith("word/media/")}
    return text, alt, images


def verify_showcase_receipt(directory, name, page_count):
    """Compare retained Word evidence to its package and all expected PNG files."""
    docx = directory / f"{name}.docx"
    receipt = json.loads((directory / f"{name}-word.json").read_bytes())
    require(receipt["docx"] == docx.name
            and receipt["docx_sha256"] == hashlib.sha256(docx.read_bytes()).hexdigest(),
            f"showcase DOCX receipt differs: {name}")
    require(re.fullmatch(r"Microsoft Word for Mac [0-9.]+", receipt["renderer"])
            and len(receipt["pages"]) == page_count, f"invalid Word receipt: {name}")
    pages = directory / f"{name}-pages"
    expected_names = {f"page-{n:02}.png" for n in range(1, page_count + 1)}
    require({path.name for path in pages.iterdir()} == expected_names,
            f"showcase page files differ: {name}")
    for number, page in enumerate(receipt["pages"], 1):
        picture = pages / f"page-{number:02}.png"
        data = picture.read_bytes()
        require(type(page["page"]) is int and page["page"] == number
                and page["render"] == picture.relative_to(directory).as_posix()
                and page["sha256"] == hashlib.sha256(data).hexdigest(),
                f"showcase page receipt differs: {name} page {number}")
        require(data.startswith(b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR") and len(data) >= 33
                and list(struct.unpack(">II", data[16:24])) == page["dimensions_px"] == [953, 1348],
                f"showcase page dimensions differ: {name} page {number}")
        faces = page["observed_text_by_face"]
        require(isinstance(faces, dict) and faces
                and all(face.strip() and isinstance(text, str) and text.strip()
                        for face, text in faces.items()),
                f"missing Word text-face observations: {name} page {number}")


def verify_showcase(directory):
    shutil.copytree(ROOT / SHOWCASE, directory / SHOWCASE)
    output_dir = directory / "showcase"
    output_dir.mkdir()
    scripts = directory / "kmdstudio/scripts"
    python = [sys.executable, "-E", "-s", "-S", "-B"]
    for name, (page_count, fonts) in SHOWCASE_EDITIONS.items():
        source = name.removesuffix("-portable")
        source_hash, native_hash = SHOWCASE_CONTENT[source]
        frozen = directory / SHOWCASE / f"{source}.source.md"
        require(hashlib.sha256(frozen.read_bytes()).hexdigest() == source_hash,
                f"showcase frozen source differs: {source}")
        fixture = SHOWCASE / f"{source}.json"
        manifest = SHOWCASE / "assets" / f"{source}.json"
        manifest_hash = SHOWCASE_MANIFESTS.get(source, "")
        manifest_args = ["--asset-manifest", manifest.as_posix(),
                         "--asset-manifest-sha256", manifest_hash] if manifest_hash else []
        font_args = [arg for font in fonts for arg in ("--available-font", font)]
        output = output_dir / f"{name}.docx"
        subprocess.run(
            [*python, str(scripts / "generate.py"), "--root", str(directory),
             "--spec", fixture.as_posix(), "--output", output.relative_to(directory).as_posix(),
             *manifest_args, *font_args],
            cwd=directory.parent, check=True, capture_output=True, timeout=30,
        )
        retained = SHOWCASE_ARTIFACTS / output.name
        # Verify the retained ZIP with the independent verifier in the unpacked skill.
        subprocess.run([*python, "-c", """
import sys
from pathlib import Path
from guard import read_json, verified_assets
from raster import verified_rasters
from review_docx import check_docx
from spec import validate_spec

root, fixture, retained, manifest, digest, *fonts = sys.argv[1:]
assets = verified_assets()
if digest:
    assets.update(verified_rasters(Path(root), manifest, digest))
spec = read_json(Path(root) / fixture)
validate_spec(spec, assets, fonts)
check_docx(Path(retained).read_bytes(), assets, spec=spec, available_fonts=fonts)
""", str(directory), fixture.as_posix(), str(retained), manifest.as_posix(), manifest_hash,
                        *fonts], cwd=scripts, check=True, capture_output=True, timeout=30)
        candidate = parts(output)
        require(candidate == parts(retained), f"showcase retained OOXML differs: {name}")
        native = json.dumps(source_signature(candidate), ensure_ascii=False, sort_keys=True,
                            separators=(",", ":")).encode("utf-8")
        require(hashlib.sha256(native).hexdigest() == native_hash,
                f"showcase native text, descriptions or art changed: {name}")
        verify_showcase_receipt(SHOWCASE_ARTIFACTS, name, page_count)
        print(f"{name} package, frozen native content and retained Word receipt PASS")
    print("Showcase verification used declared font names. Word rendering and visual review are separate.")


def verify_document_excellence(directory):
    generator = directory / "kmdstudio/scripts/generate.py"
    output_dir = directory / "document-excellence"
    output_dir.mkdir()
    for name, asset_manifest in EXCELLENCE_ASSETS.items():
        frozen_source = directory / EXCELLENCE / "baseline" / (name + ".json")
        require(hashlib.sha256(frozen_source.read_bytes()).hexdigest() == EXCELLENCE_SOURCES[name],
                f"frozen source differs: {name}")
        fixture = EXCELLENCE / "candidate" / (name + ".json")
        output = output_dir / (name + ".docx")
        manifest_args = []
        if asset_manifest:
            manifest, digest = asset_manifest
            manifest_args = ["--asset-manifest", manifest.as_posix(), "--asset-manifest-sha256", digest]
        subprocess.run(
            [sys.executable, "-E", "-s", "-S", "-B", str(generator), "--root", str(directory),
             "--spec", fixture.as_posix(), "--output", output.relative_to(directory).as_posix(),
             *manifest_args],
            cwd=directory.parent, check=True, capture_output=True, timeout=30,
        )
        verify_output(output, fixture, json.loads((directory / fixture).read_bytes()), directory)
        candidate = parts(output)
        retained = parts(EXCELLENCE_ARTIFACTS / "candidate" / output.name)
        baseline = parts(EXCELLENCE_ARTIFACTS / "baseline" / output.name)
        require(candidate == retained, f"retained Document Excellence output differs: {name}")
        require(source_signature(candidate) == source_signature(baseline),
                f"ordered native content, descriptions or reviewed art differ: {name}")
        print(f"{name} frozen content and portable Document Excellence generation PASS")


def native_tables(package):
    document = ET.fromstring(package["word/document.xml"])
    return [
        [[native_text(cell) for cell in row.findall(W + "tc")] for row in table.findall(W + "tr")]
        for table in document.iter(W + "tbl")
    ]


def isolation_layout(brief):
    brief = copy.deepcopy(brief)
    design = brief["design"]["tokens"]
    design.pop("typography")
    design["spacing"].pop("paragraph_pt", None)
    for block in brief["blocks"]:
        block.pop("measure_percent", None)
    return brief


def verify_editorial_typography(directory):
    python = [sys.executable, "-E", "-s", "-S", "-B"]
    generator = directory / "kmdstudio/scripts/generate.py"
    baseline_archive = EDITORIAL_ARTIFACTS / "kmdstudio-267f873.zip"
    require(hashlib.sha256(baseline_archive.read_bytes()).hexdigest() == EDITORIAL_BASELINE_HASH,
            "typography baseline skill archive changed")
    frozen_directory = directory / "editorial-baseline"
    with ZipFile(baseline_archive) as archive:
        archive.extractall(frozen_directory)
    frozen_briefs = {
        name: (EDITORIAL / "baseline" if name == "radio-archive" else EXCELLENCE / "candidate")
        / (name + ".json") for name in EDITORIAL_SOURCE_HASHES
    }
    for name, path in frozen_briefs.items():
        require(hashlib.sha256((directory / path).read_bytes()).hexdigest()
                == EDITORIAL_SOURCE_HASHES[name], f"frozen typography brief changed: {name}")
    baseline = directory / "radio-archive-baseline.docx"
    subprocess.run(
        [*python, str(frozen_directory / "kmdstudio/scripts/generate.py"), "--root", str(directory),
         "--spec", frozen_briefs["radio-archive"].as_posix(), "--output", baseline.name],
        cwd=directory.parent, check=True, capture_output=True, timeout=30,
    )
    radio = parts(EDITORIAL_ARTIFACTS / "baseline/radio-archive.docx")
    require(parts(baseline) == radio, "retained frozen archive migration output differs")
    for edition, fonts in EDITORIAL_EDITIONS.items():
        relative = Path(edition)
        fixture = EDITORIAL / relative.with_suffix(".json")
        output = directory / f"editorial-{relative.parent.name}-{relative.name}.docx"
        brief = json.loads((directory / fixture).read_bytes())
        args = []
        if manifest := EXCELLENCE_ASSETS.get(relative.name):
            args += ["--asset-manifest", manifest[0].as_posix(), "--asset-manifest-sha256", manifest[1]]
        for family in fonts:
            args.extend(("--available-font", family))
        subprocess.run(
            [*python, str(generator), "--root", str(directory),
             "--spec", fixture.as_posix(), "--output", output.name, *args],
            cwd=directory.parent, check=True, capture_output=True, timeout=30,
        )
        verify_output(output, fixture, brief, directory)
        candidate = parts(output)
        retained = parts(EDITORIAL_ARTIFACTS / relative.with_suffix(".docx"))
        require(candidate == retained, f"retained editorial OOXML differs: {edition}")
        if relative.name in frozen_briefs:
            reference = radio if relative.name == "radio-archive" else parts(
                EXCELLENCE_ARTIFACTS / "candidate" / (relative.name + ".docx"))
            require(source_signature(reference) == source_signature(candidate)
                    and native_tables(reference) == native_tables(candidate),
                    f"frozen native text, table cells, alt text or art changed: {edition}")
            if relative.parent.name == "isolation":
                original = json.loads((directory / frozen_briefs[relative.name]).read_bytes())
                require(isolation_layout(brief) == isolation_layout(original),
                        f"layout or content changed in typography isolation: {edition}")
        print(f"{edition} clean-package CLI, retained OOXML and source checks PASS")


def verify_design_knowledge(directory):
    source_data = (directory / KNOWLEDGE / "source.md").read_bytes()
    require(hashlib.sha256(source_data).hexdigest() == KNOWLEDGE_SOURCE_HASH, "frozen source changed")
    source = source_data.decode("utf-8").replace("**", "")
    lesson_code = source.split("```python\n", 1)[1].split("\n```", 1)[0]
    retained = directory / KNOWLEDGE_ARTIFACTS
    shutil.copytree(ROOT / KNOWLEDGE_ARTIFACTS, retained, ignore=shutil.ignore_patterns("*.zip", "review"))
    baseline = parts(directory / QUALITY_ARTIFACTS / "cooler-route-refined.docx")
    baseline_source = source_signature(baseline)
    python = [sys.executable, "-E", "-s", "-S", "-B"]
    scripts = directory / "kmdstudio/scripts"
    fixtures = sorted((directory / KNOWLEDGE).glob("*.json"))
    fixtures += sorted((directory / KNOWLEDGE / "intermediate").glob("*.json"))
    require(len(fixtures) == 9, "expected five final and four intermediate design benchmarks")
    reports = []
    publication = []
    for path in fixtures:
        fixture = path.relative_to(directory)
        brief = json.loads(path.read_bytes())
        output = directory / (path.stem + ".docx")
        manifest_args = []
        if path.stem.startswith("cooler-route"):
            manifest_args = ["--asset-manifest", CREATIVE_MANIFEST.as_posix(),
                             "--asset-manifest-sha256", CREATIVE_MANIFEST_HASH]
        if path.stem.startswith("edge-of-the-water"):
            manifest_args = ["--asset-manifest", KNOWLEDGE_MANIFEST.as_posix(),
                             "--asset-manifest-sha256", KNOWLEDGE_MANIFEST_HASH]
        start = time.perf_counter()
        subprocess.run([*python, str(scripts / "generate.py"), "--root", str(directory),
                        "--spec", fixture.as_posix(), "--output", output.name, *manifest_args],
                       cwd=directory.parent, check=True, capture_output=True, timeout=30)
        elapsed = time.perf_counter() - start
        verify_output(output, fixture, brief, directory)
        package = parts(output)
        require(package == parts(retained / output.name), f"retained design benchmark differs: {output.name}")
        text, alt, images = source_signature(package)
        if path.stem.startswith("cooler-route"):
            require((text, alt, images) == baseline_source, "the report changed frozen native content or art")
            table = next(block for block in brief["blocks"] if block["kind"] == "table")
            for column in (1, 2, 3):
                require(sum(Decimal(row[column]) for row in table["rows"][:-1])
                        == Decimal(table["rows"][-1][column]), "the report totals differ")
            if path.parent.name != "intermediate":
                reports.append(package)
        else:
            require(all(item in source for item in [*alt, *(item for item in text if item != "↓")]),
                    "new native content differs from frozen source")
        if path.stem.startswith("edge-of-the-water"):
            publication.append((Counter(text), alt, images))
        if path.stem == "rolling-window":
            table = next(block for block in brief["blocks"] if block["kind"] == "table")
            require(lesson_code in text and "word/settings.xml" in package, "lesson code or mode differs")
            require([sum(map(int, row[1].split(", "))) for row in table["rows"]]
                    == [int(row[2]) for row in table["rows"]] == [13, 15, 11], "worked trace differs")
        if path.stem == "reading-room-booking":
            fees = next(block["rows"] for block in brief["blocks"] if block["kind"] == "table")
            require(sum(Decimal(row[1]) for row in fees[:-1]) == Decimal(fees[-1][1]) == Decimal("155.00"),
                    "booking total differs")
        print(f"{output.name} {output.stat().st_size} bytes {elapsed * 1000:.0f} ms, retained OOXML PASS")
    require(len(reports) == 2 and all(len({baseline[name], *(report[name] for report in reports)}) == 3
                                     for name in ("word/document.xml", "word/styles.xml")),
            "the report editions need three distinct compositions and type systems")
    require(len(publication) == 3 and all(stage == publication[0] for stage in publication),
            "exhibition corrections changed native text, descriptions or artwork")
    records = sorted((directory / KNOWLEDGE / "records").glob("*.json"))
    require(len(records) == 3, "expected three candidate correction records")
    for record in records:
        subprocess.run([*python, str(scripts / "review_quality.py"), "--root", str(directory),
                        "--record", record.relative_to(directory).as_posix()],
                       cwd=directory.parent, check=True, capture_output=True, timeout=30)
    print("design source, report editions, computations and correction records PASS")


def slide_objects(package, count):
    slides = []
    for number in range(1, count + 1):
        root = ET.fromstring(package[f"ppt/slides/slide{number}.xml"])
        tree = root.find(P + "cSld")
        objects = {
            next(shape.iter(P + "cNvPr")).get("name"): shape
            for shape in tree.find(P + "spTree")[2:]
        }
        slides.append((tree.get("name"), objects))
    return slides


def presentation_source(package, slides, spec):
    signature = []
    for slide, (_, objects) in zip(spec["slides"], slides, strict=True):
        signature.append([
            (item["id"], item["kind"],
             [node.text or "" for node in objects[item["id"]].iter(A + "t")],
             [node.get("descr") for node in objects[item["id"]].iter(P + "cNvPr")])
            for item in slide["items"] if item["kind"] not in {"rect", "line"}
        ])
    images = {path: content for path, content in package.items() if path.startswith("ppt/media/")}
    return signature, images


def verify_presentation_measurements(slides):
    objects = dict(slides)["refill-evidence"]
    full, pilot = [objects[f"measure-refill-evidence-{kind}"] for kind in ("full", "pilot")]
    axis = objects["measure-refill-evidence-baseline"]
    origins = [int(shape.find(f"{P}spPr/{A}xfrm/{A}off").get("x")) for shape in (full, pilot, axis)]
    widths = [int(shape.find(f"{P}spPr/{A}xfrm/{A}ext").get("cx")) for shape in (full, pilot, axis)]
    values = [next(objects[f"refill-evidence-{kind}-value"].iter(A + "t")).text
              for kind in ("baseline", "pilot")]
    unit = next(objects["refill-evidence-unit"].iter(A + "t")).text
    require(origins[0] == origins[1] == origins[2] + widths[2], "bars do not share the zero axis")
    require(values == ["4.0 kg", "1.6 kg"] and widths[0] * 2 == widths[1] * 5
            and unit == "kg of single-use packaging per 100 completed uses",
            "editable packaging values, bar proportions or units differ")
    table = dict(slides)["refill-review"]["refill-review-data"]
    cells = [element.text for element in table.iter(A + "t")]
    require(all(value in cells for value in ("42 s", "At most 45 s", "1.6 kg", "Below 4.0 kg")),
            "editable decision table differs from the frozen measurements")


def verify_presentations(directory, retained):
    scripts = directory / "kmdstudio/scripts"
    python = [sys.executable, "-E", "-s", "-S", "-B"]
    editions = []
    for name in PRESENTATION_NAMES:
        path = PRESENTATIONS / f"{name}.json"
        spec = json.loads((directory / path).read_bytes())
        output = name + ".pptx"
        args = ["--root", str(directory), "--spec", path.as_posix()]
        if any(item["kind"] == "image" for slide in spec["slides"] for item in slide["items"]):
            args.extend(["--asset-manifest", KNOWLEDGE_MANIFEST.as_posix(),
                         "--asset-manifest-sha256", KNOWLEDGE_MANIFEST_HASH])
        start = time.perf_counter()
        for script, arguments in (("generate.py", ["--format", "pptx", "--output", output]),
                                  ("review_pptx.py", ["--input", output])):
            subprocess.run([*python, str(scripts / script), *args, *arguments],
                           cwd=directory.parent, check=True, capture_output=True, timeout=30)
        elapsed = time.perf_counter() - start
        artifact = directory / output
        if retained:
            require(artifact.read_bytes() == (retained / output).read_bytes(),
                    f"retained presentation differs: {output}")
        package = parts(artifact)
        slides = slide_objects(package, len(spec["slides"]))
        if name.startswith("edge-"):
            editions.append(presentation_source(package, slides, spec))
        if name == "refill-pilot":
            verify_presentation_measurements(slides)
        print(f"{output} {len(spec['slides'])} slides, {artifact.stat().st_size} bytes, "
              f"{elapsed * 1000:.0f} ms, clean-package generation and review PASS")
    require(editions[0] == editions[1], "exhibition editions differ in native source content or images")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--build", type=Path, help="write a new portable skill archive")
    modes.add_argument("--archive", type=Path, help="verify an existing candidate archive")
    parser.add_argument("--networking-output", type=Path,
                        help="also save the verified networking pair in an existing directory")
    parser.add_argument("--creative-output", type=Path,
                        help="also save the five creative benchmark DOCX files in an existing directory")
    parser.add_argument("--quality-output", type=Path,
                        help="also save the seven quality benchmark stages in an existing directory")
    parser.add_argument("--presentation-artifacts", type=Path,
                        help="compare the four generated PPTX benchmarks with retained files")
    args = parser.parse_args()
    version = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]["version"]
    files = skill_files()
    with tempfile.TemporaryDirectory(prefix="kmdstudio-bundle-") as tmp:
        directory = Path(tmp).resolve(strict=True)
        archive = args.archive or args.build or directory / f"kmdstudio-{version}.zip"
        if args.archive is None:
            build_bundle(archive, files)
        unpack(archive, files, directory)
        verify_cli(directory)
        verify_networking(directory, args.networking_output)
        verify_creative(directory, args.creative_output)
        verify_quality(directory, args.quality_output)
        verify_design_knowledge(directory)
        verify_presentations(directory, args.presentation_artifacts)
        verify_document_excellence(directory)
        verify_editorial_typography(directory)
        verify_showcase(directory)
        print(f"{len(files)} canonical skill files, {archive.stat().st_size} archive bytes")


if __name__ == "__main__":
    main()
