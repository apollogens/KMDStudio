import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile

from evals import run
from evals.judge import CT, MAIN_TYPE, OFFICE_REL, REL, W, assess, read_trace
from evals.run import make_smoke, run_bounded

TURN = {"type": "turn.completed", "usage": {"input_tokens": 120}}


def event(kind, **values):
    return {"type": "item.completed", "item": {"type": kind, **values}}


class EvaluationTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.work = Path(temp.name)

    def test_smoke_requires_read_write_and_exact_final_text(self):
        case = make_smoke()
        self.assertNotEqual(case["fixture"], make_smoke()["fixture"])
        self.assertNotIn(case["smoke"], case["prompt"])
        read = event("command_execution", command=f"Get-Content {case['fixture_name']}",
                     aggregated_output=case["fixture"], status="completed", exit_code=0)
        correct = event("agent_message", text=case["smoke"])
        proof = self.work / case["smoke_output"]
        self.assertEqual(assess(self.work, case, [read, correct, TURN])["task"], "FAIL")
        proof.write_bytes(case["fixture"].encode() + b"extra")
        self.assertEqual(assess(self.work, case, [read, correct, TURN])["task"], "FAIL")
        proof.write_bytes(case["fixture"].encode())
        result = assess(self.work, case, [read, correct, TURN])
        self.assertTrue(result["fixture_access"])
        self.assertTrue(result["workspace_write"])
        self.assertEqual(result["acceptance"], "PASS")
        for events in (
            [correct, TURN],
            [read, correct, event("agent_message", text="different"), TURN],
            [read, event("agent_message", text="different"), TURN],
            [{"type": "item.completed", "item": read["item"] | {"exit_code": 1}},
             correct, TURN],
        ):
            with self.subTest(events=events):
                self.assertEqual(assess(self.work, case, events)["task"], "FAIL")

    def test_pilot_tracks_and_host_gate(self):
        project = self.work / "project"
        (project / "evals").mkdir(parents=True)
        (project / "evals/cases.json").write_text(json.dumps([
            {"id": "natural-a"}, {"id": "natural-b"}, {"id": "explicit", "invocation": "explicit"},
        ]), encoding="utf-8")
        argv = ["run.py", "--codex", sys.executable, "--model", "test", "--candidate", "fixture.zip",
                "--candidate-sha256", "synthetic"]
        for selected, smoke_status, invocations, expected in (
            (["natural-a"], "FAIL", ["smoke"], 2),
            (["natural-a", "natural-b"], "PASS",
             ["smoke", "ordinary", "previous", "candidate", "ordinary", "previous", "candidate"], 2),
            (["explicit"], "PASS", ["smoke", "previous", "candidate"], 2),
        ):
            with self.subTest(selected=selected, smoke=smoke_status):
                def outcome(config, work, report, case, variant, timeout):
                    status = smoke_status if variant == "smoke" else "PASS"
                    if case["id"] == "natural-a" and variant == "ordinary":
                        status = "FAIL"
                    return {"status": status,
                            "activation": "NOT RUN" if variant != "previous" else "PASS"}

                case_args = [arg for case in selected for arg in ("--case", case)]
                with (patch.object(run, "PROJECT", project),
                      patch.object(run, "check_discovery"),
                      patch.object(run.tempfile, "mkdtemp", side_effect=[project, self.work / "isolated"]),
                      patch.object(run, "run_case", side_effect=outcome) as cases,
                      patch.object(sys, "argv", argv + case_args),
                      patch("builtins.print")):
                    self.assertEqual(run.main(), expected)
                    self.assertEqual([call.args[4] for call in cases.call_args_list], invocations)
        mixed = argv + ["--case", "natural-a", "--case", "explicit"]
        with (patch.object(run, "PROJECT", project), patch.object(sys, "argv", mixed),
              patch("sys.stderr"), self.assertRaises(SystemExit) as failure):
            run.main()
        self.assertEqual(failure.exception.code, 2)

    def test_failed_command_is_not_task_success(self):
        failure = event("command_execution", status="failed", exit_code=1)
        report = assess(self.work, {}, [failure, TURN])
        self.assertEqual((report["transport"], report["status"], report["failed_commands"]),
                         ("PASS", "FAIL", 1))

    def test_missing_or_incorrect_artifact_after_completed_turn(self):
        case = {"artifacts": ["status.docx"], "required_text": ["Source title"]}
        report = assess(self.work, case, [TURN])
        self.assertEqual((report["artifact"], report["reason"]), ("FAIL", "missing artifact"))
        artifact = self.work / "status.docx"
        with ZipFile(artifact, "w") as package:
            package.writestr("[Content_Types].xml",
                             f'<Types xmlns="{CT[1:-1]}"><Override PartName="/word/document.xml" '
                             f'ContentType="{MAIN_TYPE}"/></Types>')
            package.writestr("_rels/.rels",
                             f'<Relationships xmlns="{REL[1:-1]}"><Relationship '
                             f'Id="rId1" Target="word/document.xml" Type="{OFFICE_REL}"/></Relationships>')
            package.writestr("word/document.xml", (
                f'<w:document xmlns:w="{W[1:-1]}"><w:body>'
                '<w:p><w:r><w:t>Different title</w:t></w:r></w:p></w:body></w:document>'
            ))
        self.assertEqual(assess(self.work, case, [TURN])["artifact"], "FAIL")
        case["required_text"] = ["Different title"]
        match = assess(self.work, case, [TURN])
        self.assertEqual((match["artifact"], match["task"], match["acceptance"]),
                         ("PASS", "PASS", "NOT RUN"))

    def test_incomplete_jsonl_never_passes_even_after_completed_turn(self):
        path = self.work / "trace"
        path.write_bytes(json.dumps(TURN).encode() + b'\n{"type":')
        records, error = read_trace(path)
        report = assess(self.work, {}, records, trace_error=error)
        self.assertTrue(report["turn_completed"])
        self.assertEqual((report["transport"], report["trace"], report["status"]),
                         ("PASS", "BLOCKED", "BLOCKED"))

    def test_process_timeout_has_bounded_cleanup(self):
        paths = self.work / "stdout", self.work / "stderr"
        reason = run_bounded([sys.executable, "-I", "-B", "-c", "import time; time.sleep(10)"],
                             self.work, paths, timeout=.3)
        self.assertTrue(reason.startswith("timeout"), reason)
        report = assess(self.work, {}, [], stop_reason=reason)
        self.assertEqual((report["transport"], report["status"]), ("BLOCKED", "BLOCKED"))
