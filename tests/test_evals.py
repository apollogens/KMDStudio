import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile

from evals import run
from evals.judge import CT, GENERATOR_PASS, MAIN_TYPE, OFFICE_REL, REL, W, assess, read_trace
from evals.run import make_smoke, run_bounded

START = [{"type": "thread.started", "thread_id": "test"}, {"type": "turn.started"}]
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
        proof.write_bytes(case["fixture"].replace("\n", "\r\n").encode())
        self.assertFalse(assess(self.work, case, [read, correct, TURN])["workspace_write"])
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
        comparison = ["--baseline", "frozen-iv.zip", "--baseline-sha256", "synthetic-iv"]
        for selected, smoke_status, extra_args, variants, invocations in (
            (["natural-a"], "FAIL", [], ["ordinary", "previous", "candidate"], ["smoke"]),
            (["natural-a", "natural-b"], "PASS", [], ["ordinary", "previous", "candidate"],
             ["smoke", "ordinary", "ordinary", "previous", "previous", "candidate", "candidate"]),
            (["natural-a", "natural-b"], "PASS", [*comparison, "--include-excellence-ii"],
             ["ordinary", "excellence-ii", "previous", "candidate"],
             ["smoke", "ordinary", "ordinary", "excellence-ii", "excellence-ii", "previous",
              "previous", "candidate", "candidate"]),
            (["explicit"], "PASS", [], ["previous", "candidate"],
             ["smoke", "previous", "candidate"]),
        ):
            with self.subTest(selected=selected, smoke=smoke_status, variants=variants):
                def outcome(config, work, report, case, variant, timeout):
                    status = smoke_status if variant == "smoke" else "PASS"
                    if case["id"] == "natural-a" and variant == "ordinary":
                        status = "FAIL"
                    return {"status": status,
                            "activation": "PARTIAL" if variant == "previous" else "NOT RUN",
                            "generator_success_observed": variant == "previous"}

                case_args = [arg for case in selected for arg in ("--case", case)]
                with (patch.object(run, "PROJECT", project),
                      patch.object(run, "check_discovery"),
                      patch.object(run.tempfile, "mkdtemp", side_effect=[project, self.work / "isolated"]),
                      patch.object(run, "run_case", side_effect=outcome) as cases,
                      patch.object(sys, "argv", argv + case_args + extra_args),
                      patch("builtins.print")):
                    self.assertEqual(run.main(), 2)
                    self.assertEqual([call.args[4] for call in cases.call_args_list], invocations)
                    summary = json.loads((project / "status.json").read_text(encoding="utf-8"))
                    self.assertEqual(summary["smoke"]["status"], smoke_status)
                    self.assertEqual(summary["plan"]["cases"], selected)
                    self.assertEqual(summary["plan"]["variants"], variants)
                    self.assertEqual(summary["workspaces"], str((self.work / "isolated").resolve()))
                    if smoke_status == "FAIL":
                        self.assertEqual(summary["cases"], {})
                    elif "natural-a" in summary["cases"]:
                        self.assertEqual(summary["cases"]["natural-a"]["ordinary"]["status"], "FAIL")
                    if "excellence-ii" in variants:
                        self.assertEqual(summary["archives"]["excellence_ii_sha256"], run.EXCELLENCE_II_HASH)
        for invalid in (
            ["--case", "natural-a", "--case", "explicit"],
            ["--case", "explicit", *comparison, "--include-excellence-ii"],
            ["--case", "natural-a", "--include-excellence-ii"],
            ["--case", "natural-a", *comparison, "--include-excellence-ii", "--smoke-only"],
        ):
            with (patch.object(run, "PROJECT", project), patch.object(sys, "argv", argv + invalid),
                  patch("sys.stderr"), self.assertRaises(SystemExit) as failure):
                run.main()
            self.assertEqual(failure.exception.code, 2)

    def test_optional_excellence_ii_arm_uses_the_verified_historical_skill(self):
        run.install_skill(None, self.work, "excellence-ii")
        descriptor = self.work / ".agents/skills/kmdstudio/SKILL.md"
        with ZipFile(run.EXCELLENCE_II) as frozen:
            self.assertEqual(descriptor.read_bytes(), frozen.read("kmdstudio/SKILL.md"))

    def test_discovery_checks_home_locations_and_aliased_metadata(self):
        home = self.work / "home"
        skills = home / ".agents/skills"
        alias = skills / "local-authoring"
        alias.mkdir(parents=True)
        work = self.work / "pilot"
        descriptor = alias / "SKILL.md"
        with (patch.object(Path, "home", return_value=home),
              patch.dict(run.os.environ, {"CODEX_HOME": str(home / ".codex")})):
            descriptor.write_text("---\nname: different-skill\n---\n", encoding="utf-8")
            run.check_discovery(work)
            descriptor.write_text('---\nname: "kmdstudio"\n---\n', encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "aliased"):
                run.check_discovery(work)
            descriptor.unlink()
            (skills / "kmdstudio").mkdir()
            with self.assertRaisesRegex(ValueError, "already installed"):
                run.check_discovery(work)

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
                '<w:p><w:r><w:t>Different title</w:t></w:r></w:p>'
                '<w:tbl><w:tr><w:tc><w:p><w:r><w:t>6</w:t></w:r></w:p></w:tc></w:tr></w:tbl>'
                '</w:body></w:document>'
            ))
        mismatch = assess(self.work, case, [TURN])
        self.assertEqual((mismatch["artifact"], mismatch["package_screen"],
                          mismatch["editability"], mismatch["content_fidelity"]),
                         ("FAIL", "PASS", "PASS", "FAIL"))
        case["required_text"] = ["Different title"]
        recovered = event("command_execution", status="failed", exit_code=1)
        match = assess(self.work, case, [recovered, TURN])
        self.assertEqual((match["artifact"], match["task"], match["acceptance"]),
                         ("PASS", "PASS", "NOT RUN"))
        self.assertEqual(match["failed_commands"], 1)
        self.assertEqual(match["activation"], "NOT RUN")
        self.assertEqual(match["generator_invocation"], "NOT RUN")
        case["required_phrases"] = ["Different"]
        self.assertEqual(assess(self.work, case, [TURN])["content_fidelity"], "PASS")
        case["required_phrases"] = ["Unrecorded place name"]
        self.assertEqual(assess(self.work, case, [TURN])["content_fidelity"], "FAIL")
        case["required_phrases"] = []
        case["required_rows"] = [["5"]]
        wrong_cell = assess(self.work, case, [TURN])
        self.assertEqual((wrong_cell["editability"], wrong_cell["content_fidelity"]), ("PASS", "FAIL"))
        case["required_rows"] = [["6"]]
        self.assertEqual(assess(self.work, case, [TURN])["content_fidelity"], "PASS")

    def test_artifact_and_generator_evidence_are_independent(self):
        case = {"artifacts": ["status.docx"]}
        script = "./.agents/skills/kmdstudio/scripts/generate.py"
        mention = event("command_execution", command=f"cat {script}", status="completed",
                        exit_code=0, aggregated_output="")
        invocation = event("command_execution",
                           command=f"python3 {script} --root . --spec brief.json --output status.docx",
                           status="completed", exit_code=0, aggregated_output=GENERATOR_PASS + "\n")
        signal = assess(self.work, case, [mention, TURN])
        self.assertEqual((signal["activation"], signal["generator_invocation"]), ("NOT RUN", "NOT RUN"))
        result = assess(self.work, case, [invocation, TURN])
        self.assertEqual((result["artifact"], result["activation"], result["generator_invocation"]),
                         ("FAIL", "PARTIAL", "PARTIAL"))
        self.assertTrue(result["generator_success_observed"])
        self.assertEqual((result["generator_attempts_observed"], result["tool_events"]), (1, 1))
        blocked = assess(self.work, case, [invocation, TURN], trace_error="truncated")
        self.assertEqual(blocked["generator_invocation"], "BLOCKED")

    def test_jsonl_requires_one_closed_turn_and_all_started_items(self):
        path = self.work / "trace"
        item = {"id": "test-command", "type": "command_execution"}
        start = {"type": "item.started", "item": item}
        complete = {"type": "item.completed", "item": item}
        for records, error_expected in (
            ([TURN], True),
            ([*START, start, TURN], True),
            ([*START, start, complete, TURN], False),
            ([*START, complete, TURN], False),
            ([*START, complete, TURN, complete], True),
            ([*START, TURN, TURN], True),
        ):
            with self.subTest(records=records):
                path.write_text("".join(json.dumps(record) + "\n" for record in records),
                                encoding="utf-8")
                _, error = read_trace(path)
                self.assertEqual(bool(error), error_expected)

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
