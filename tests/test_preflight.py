import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from test_kmdstudio import ROOT

# isort: split
from generate import build_document
from review_docx import read_archive
from review_quality import verify_record

CLI = ROOT / "skills/kmdstudio/scripts/generate.py"
STRESS = ROOT / "examples/benchmarks/adaptive-design/dispatch-exception.json"
EVIDENCE = ROOT / "artifacts/document-excellence-v"


class PreflightTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        self.brief = json.loads(STRESS.read_text(encoding="utf-8"))

    def invoke(self, *args, reference="brief.json", preflight=True):
        (self.root / "brief.json").write_text(json.dumps(self.brief), encoding="utf-8")
        return subprocess.run(
            [sys.executable, "-E", "-s", "-S", "-B", str(CLI), "--root", str(self.root),
             "--spec", reference, *(["--preflight"] if preflight else []), *args],
            check=False, capture_output=True, text=True, encoding="utf-8",
        )

    def test_table_pressure_is_advisory_and_does_not_write(self):
        result = self.invoke()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("GEOMETRY KMD-PF-101 register column 1", result.stdout)
        self.assertIn("ADVISORY KMD-PF-201 register column 1", result.stdout)
        self.assertIn("RENDERER KMD-PF-301", result.stdout)
        self.assertNotIn("RECONCILE-104", result.stdout)
        self.assertEqual([p.name for p in self.root.iterdir()], ["brief.json"])
        generated = self.invoke("--output", "result.docx", preflight=False)
        self.assertEqual(generated.returncode, 0, generated.stderr)
        self.brief["blocks"][2]["column_weights"] = [6, 7, 3, 3, 3]
        improved = self.invoke()
        self.assertEqual(improved.returncode, 0, improved.stderr)
        self.assertNotIn("register column 1", improved.stdout)

    def test_existing_validation_blocks_invalid_brief_and_cli_combinations(self):
        self.brief["blocks"][2]["rows"][0].pop()
        for options, message in (
            ({}, "same width as their headers"),
            ({"reference": "../brief.json"}, "unsafe path component"),
        ):
            with self.subTest(options=options):
                result = self.invoke(**options)
                self.assertEqual(result.returncode, 2)
                self.assertIn(message, result.stderr)
        self.assertEqual(self.invoke("--output", "bad.docx").returncode, 2)
        self.assertEqual(self.invoke("--format", "pptx").returncode, 2)
        result = self.invoke("--asset-manifest", "unapproved.json")
        self.assertIn("both illustration manifest options", result.stderr)
        self.assertEqual([p.name for p in self.root.iterdir()], ["brief.json"])
        self.brief = json.loads(STRESS.read_text(encoding="utf-8"))
        self.brief["formats"] = ["pdf"]
        result = self.invoke()
        self.assertEqual(result.returncode, 2)
        self.assertIn("does not request DOCX", result.stderr)

    def test_code_and_optional_font_are_reported_with_effective_mode(self):
        self.brief = json.loads(
            (ROOT / "examples/benchmarks/visual-intelligence/binary-search-boundaries.json")
            .read_text(encoding="utf-8")
        )
        self.brief["design"]["tokens"]["typography"].update(
            monospace_font="JetBrains Mono", code_pt=13,
        )
        result = self.invoke()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("ADVISORY KMD-PF-202 listing line", result.stdout)
        self.assertIn("RENDERER KMD-PF-302 JetBrains Mono", result.stdout)
        self.brief["mode"] = "hybrid"
        result = self.invoke()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("RESOLVED KMD-PF-102 JetBrains Mono -> Consolas", result.stdout)
        result = self.invoke("--available-font", "JetBrains Mono")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn("JetBrains Mono", result.stdout)

    def test_diagnostics_are_deterministic_and_bounded(self):
        table = self.brief["blocks"][2]
        self.brief["blocks"] = [dict(table, id=f"table-{i}") for i in range(32)]
        self.brief["acceptance"]["required_ids"] = ["table-0"]
        result = self.invoke()
        self.assertEqual(result.returncode, 0, result.stderr)
        diagnostics = [line for line in result.stdout.splitlines() if " KMD-PF-" in line]
        self.assertEqual(len(diagnostics), 14)  # 12 findings, omitted count, renderer note
        self.assertIn("KMD-PF-401", result.stdout)
        self.assertEqual(self.invoke().stdout, result.stdout)

    def test_pinned_assets_and_no_bytecode_writes_from_normal_cli(self):
        source = ROOT / "examples/benchmarks/visual-intelligence"
        self.brief = json.loads((source / "reading-the-surface.json").read_text(encoding="utf-8"))
        manifest_path = "examples/benchmarks/visual-intelligence/assets/study-vessel.json"
        shutil.copytree(source, (self.root / manifest_path).parent.parent)
        digest = hashlib.sha256((self.root / manifest_path).read_bytes()).hexdigest()
        (self.root / "brief.json").write_text(json.dumps(self.brief), encoding="utf-8")
        installed = self.root / "kmdstudio"
        shutil.copytree(CLI.parents[1], installed, ignore=shutil.ignore_patterns("__pycache__"))
        before = set(self.root.rglob("*"))
        args = [sys.executable, "-E", "-s", "-S", str(installed / "scripts/generate.py"),
                "--root", str(self.root), "--spec", "brief.json", "--preflight",
                "--asset-manifest", manifest_path, "--asset-manifest-sha256"]
        valid = subprocess.run([*args, digest], check=False, capture_output=True)
        self.assertEqual(valid.returncode, 0, valid.stderr)
        invalid = subprocess.run([*args, "0" * 64], check=False, capture_output=True)
        self.assertEqual(invalid.returncode, 2, invalid.stderr)
        self.assertIn(b"manifest", invalid.stderr)
        self.assertEqual(before, set(self.root.rglob("*")))

    def test_matched_word_correction_retains_exact_native_content(self):
        refined = STRESS.with_name("dispatch-exception-refined.json")
        initial, initial_docx = build_document(STRESS)
        candidate, candidate_docx = build_document(refined)
        initial["blocks"][2]["column_weights"] = candidate["blocks"][2]["column_weights"]
        self.assertEqual(initial, candidate)
        self.assertEqual(read_archive(initial_docx),
                         read_archive((EVIDENCE / "dispatch-exception-before.docx").read_bytes()))
        self.assertEqual(read_archive(candidate_docx),
                         read_archive((EVIDENCE / "dispatch-exception-after.docx").read_bytes()))
        record = json.loads((EVIDENCE / "correction.json").read_text(encoding="utf-8"))
        verify_record(record, ROOT)
