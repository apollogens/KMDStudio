import re
import unittest

from test_kmdstudio import ROOT


class SpecTraceabilityTests(unittest.TestCase):
    def test_all_requirements_and_gates_have_evidence_rows(self):
        directory = ROOT / "specs/001-autonomous-design"
        documents = {name: (directory / f"{name}.md").read_text(encoding="utf-8")
                     for name in ("spec", "tasks", "acceptance", "evidence")}
        requirement = r"(?:FR|NFR|SEC|EXP)-\d{3}"
        expected = set(re.findall(rf"\*\*({requirement})\*\*", documents["spec"]))
        mapped = set(re.findall(rf"\b({requirement})\b", documents["tasks"]))
        evidence = set(re.findall(rf"(?m)^\| ({requirement}) \|", documents["evidence"]))
        self.assertTrue(expected)
        self.assertEqual(expected, mapped)
        self.assertEqual(expected, evidence)
        gates = set(re.findall(r"\*\*(AC-\d{3})\*\*", documents["acceptance"]))
        evidence_gates = set(re.findall(r"(?m)^\| (AC-\d{3}) \|", documents["evidence"]))
        self.assertTrue(gates)
        self.assertEqual(gates, evidence_gates)
