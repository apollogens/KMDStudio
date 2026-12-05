"""Qualify local tools and run a matched natural-request or skill-invocation pilot."""

import argparse
import hashlib
import json
import os
import re
import secrets
import signal
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path, PurePosixPath
from zipfile import BadZipFile, ZipFile

if __package__:
    from .judge import TRACE_LIMIT, assess, read_trace
else:
    from judge import TRACE_LIMIT, assess, read_trace

PROJECT = Path(__file__).resolve().parents[1]
PREVIOUS = PROJECT / "artifacts/v0.6.0rc1/kmdstudio-0.6.0rc1.zip"
PREVIOUS_HASH = "0f273897e96de60528dbe31e0ee46137b267cc75df77bbfb79f1bc1e708be98c"
EXCELLENCE_II = PROJECT / "artifacts/document-excellence-ii/kmdstudio-document-excellence-ii.zip"
EXCELLENCE_II_HASH = "407087789df5c1ddf5535bb92987fa7c0930eac9a1252b140ac770748f96a0c4"
SKILL_VARIANTS = ("previous", "candidate")
CAPTURE_LIMITS = (TRACE_LIMIT, 128 * 1024)
SKILL_NAME = re.compile(r"""(?im)^[ \t]*name:[ \t]*(?:kmdstudio|"kmdstudio"|'kmdstudio')[ \t]*(?:#.*)?$""")


def make_smoke():
    name = f"probe-{secrets.token_hex(6)}.txt"
    value = f"local-proof-{secrets.token_hex(16)}"
    return {
        "id": "tool-smoke",
        "prompt": (f"Use Python in the workspace shell to read {name}, write a byte-for-byte copy to "
                   "proof.txt in the workspace, and print its line. Reply with that exact single line."),
        "fixture_name": name,
        "fixture": value + "\n",
        "smoke": value,
        "smoke_output": "proof.txt",
    }


def check_discovery(work):
    roots = (*work.parents, Path.home())
    codex_home = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex"))
    locations = {root / channel / "skills" for root in roots for channel in (".agents", ".codex")}
    locations.add(codex_home / "skills")
    locations.update((codex_home / "plugins/cache").glob("*/*/*/skills"))
    if os.name != "nt":
        locations.add(Path("/etc/codex/skills"))
    for location in locations:
        canonical = location / "kmdstudio"
        if canonical.exists() or canonical.is_symlink():
            raise ValueError("ordinary agent may discover an already installed KMDStudio skill")
        for descriptor in location.glob("*/SKILL.md"):
            if not descriptor.is_file():
                continue
            with descriptor.open("rb") as stream:
                header = stream.read(4096).decode("utf-8-sig", errors="replace")
            fields = header.split("\n---", 1)[0].splitlines()
            if fields and fields[0] == "---" and SKILL_NAME.search("\n".join(fields[1:])):
                raise ValueError("ordinary agent may discover an aliased KMDStudio skill")


def install_skill(config, work, variant):
    if variant == "previous":
        path, digest = config.baseline or PREVIOUS, config.baseline_sha256 or PREVIOUS_HASH
    elif variant == "candidate":
        path, digest = config.candidate, config.candidate_sha256
    elif variant == "excellence-ii":
        path, digest = EXCELLENCE_II, EXCELLENCE_II_HASH
    else:
        return
    with path.open("rb") as stream:
        if hashlib.sha256(stream.read(TRACE_LIMIT + 1)).hexdigest() != digest:
            raise ValueError(f"{variant} archive hash differs")
        stream.seek(0)
        with ZipFile(stream) as archive:
            entries = archive.infolist()
            names = {entry.filename for entry in entries}
            if (len(names) != len(entries) or len(entries) > 100
                    or sum(entry.file_size for entry in entries) > TRACE_LIMIT
                    or "kmdstudio/SKILL.md" not in names):
                raise ValueError("unexpected skill archive profile")
            for entry in entries:
                name = entry.filename
                if (name != entry.orig_filename or not name.startswith("kmdstudio/")
                        or "\\" in name or any(part in {"", ".", ".."} or ":" in part
                                                for part in name.split("/"))):
                    raise ValueError("unexpected skill archive path")
                destination = work / ".agents/skills" / PurePosixPath(name)
                destination.parent.mkdir(parents=True, exist_ok=True)
                with destination.open("xb") as target:
                    target.write(archive.read(entry))


def stop_tree(process):
    try:
        if os.name == "nt":
            system = Path(os.environ.get("SystemRoot", r"C:\Windows")) / "System32/taskkill.exe"
            result = subprocess.run(
                [str(system), "/PID", str(process.pid), "/T", "/F"],
                stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                check=False, timeout=5,
            )
            return result.returncode == 0
        os.killpg(process.pid, signal.SIGKILL)
        return True
    except (OSError, subprocess.TimeoutExpired):
        return False
    finally:
        if process.poll() is None:
            try:
                process.kill()
            except ProcessLookupError:
                pass


def run_bounded(command, work, paths, timeout):
    options = ({"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP} if os.name == "nt"
               else {"start_new_session": True})
    overflow = threading.Event()
    failures = threading.Event()

    def capture(stream, path, limit):
        try:
            with path.open("xb") as output:
                while data := stream.read1(16 * 1024):
                    if len(data) > limit:
                        output.write(data[:limit])
                        overflow.set()
                        return
                    output.write(data)
                    limit -= len(data)
        except OSError:
            failures.set()
        finally:
            stream.close()

    try:
        process = subprocess.Popen(command, cwd=work, stdin=subprocess.DEVNULL,
                                   stdout=subprocess.PIPE, stderr=subprocess.PIPE, **options)
    except OSError:
        return "Codex could not launch"
    collectors = [threading.Thread(target=capture, args=(stream, path, limit), daemon=True)
                  for stream, path, limit in zip((process.stdout, process.stderr), paths,
                                                 CAPTURE_LIMITS, strict=True)]
    for collector in collectors:
        collector.start()
    deadline = time.monotonic() + timeout
    reason = None
    cleanup = False
    try:
        while (process.poll() is None or any(thread.is_alive() for thread in collectors)):
            if overflow.is_set() or failures.is_set() or time.monotonic() >= deadline:
                reason = ("trace exceeded capture limit" if overflow.is_set() else
                          "trace capture failed" if failures.is_set() else "timeout")
                break
            time.sleep(0.05)
    finally:
        if reason or process.poll() is None:
            cleanup = stop_tree(process)
        try:
            process.wait(timeout=3)
        except subprocess.TimeoutExpired:
            reason = reason or "process did not stop"
        for collector in collectors:
            collector.join(timeout=1)
    if reason:
        return reason if cleanup else reason + "; descendant cleanup unconfirmed"
    if overflow.is_set() or failures.is_set():
        return "trace capture failed or exceeded the limit"
    return None if process.returncode == 0 else f"Codex exited {process.returncode}"


def run_case(config, work, report, case, variant, timeout):
    started = time.perf_counter()
    try:
        work.mkdir(parents=True)
        report.mkdir(parents=True, exist_ok=True)
        if "fixture" in case:
            (work / case.get("fixture_name", "reference.txt")).write_bytes(case["fixture"].encode())
        install_skill(config, work, variant)
    except (OSError, ValueError, BadZipFile, RuntimeError) as exc:
        result = assess(work, case, [], f"workspace preparation failed: {exc}", "no JSONL trace")
        result["seconds"] = round(time.perf_counter() - started, 2)
        return result
    command = [
        str(config.codex), "-a", "never", "exec", "--ignore-user-config", "--ephemeral",
        "--skip-git-repo-check", "--sandbox", "workspace-write", "--json", "-m", config.model,
        "-c", f'model_reasoning_effort="{config.reasoning}"', case["prompt"],
    ]
    stdout = report / f"{variant}.jsonl"
    stopped = run_bounded(command, work, (stdout, report / f"{variant}.stderr"), timeout)
    records, error = read_trace(stdout)
    result = assess(work, case, records, stopped, error)
    result["seconds"] = round(time.perf_counter() - started, 2)
    return result


def save_summary(report, summary):
    pending = report / "status.json.tmp"
    pending.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    pending.replace(report / "status.json")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    if sys.version_info < (3, 11):
        parser.error("Evaluation requires Python 3.11 or newer")
    parser.add_argument("--codex", required=True, type=Path)
    parser.add_argument("--model", required=True)
    parser.add_argument("--reasoning", choices=("low", "medium", "high"), default="low")
    parser.add_argument("--case", action="append", help="case IDs (default: controlled-report-en)")
    parser.add_argument("--smoke-only", action="store_true")
    parser.add_argument("--include-excellence-ii", action="store_true",
                        help="add frozen Document Excellence II to a natural comparison with a baseline")
    parser.add_argument("--baseline", type=Path, help="frozen baseline archive")
    parser.add_argument("--baseline-sha256")
    parser.add_argument("--candidate", type=Path)
    parser.add_argument("--candidate-sha256")
    parser.add_argument("--timeout", type=int, default=180, choices=range(60, 301), metavar="60–300")
    args = parser.parse_args()
    args.codex = args.codex.resolve(strict=True)
    if not args.smoke_only and not (args.candidate and args.candidate_sha256):
        parser.error("a comparison requires --candidate and --candidate-sha256")
    if bool(args.baseline) != bool(args.baseline_sha256):
        parser.error("supply --baseline and --baseline-sha256 together")
    cases = json.loads((PROJECT / "evals/cases.json").read_text(encoding="utf-8"))
    chosen = set(args.case or ["controlled-report-en"])
    if chosen - {case["id"] for case in cases}:
        parser.error("unknown case ID")
    selected = [case for case in cases if case["id"] in chosen]
    tracks = {case.get("invocation", "natural") for case in selected}
    if len(tracks) != 1:
        parser.error("run natural requests and explicit skill invocation separately")
    track, = tracks
    if args.include_excellence_ii and (args.smoke_only or track != "natural" or not args.baseline):
        parser.error("--include-excellence-ii requires a natural comparison and an explicit baseline")
    if args.smoke_only:
        variants = ()
    elif track == "explicit":
        variants = SKILL_VARIANTS
    elif args.include_excellence_ii:
        variants = ("ordinary", "excellence-ii", *SKILL_VARIANTS)
    else:
        variants = ("ordinary", *SKILL_VARIANTS)
    storage = PROJECT / ".tools"
    storage.mkdir(exist_ok=True)
    report = Path(tempfile.mkdtemp(prefix="eval-", dir=storage))
    workspaces = Path(tempfile.mkdtemp(prefix="kmdstudio-eval-")).resolve()
    if workspaces.is_relative_to(PROJECT):
        parser.error("configure the OS temporary directory outside the project")
    try:
        check_discovery(workspaces)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(f"Local evidence: {report}", flush=True)
    print(f"Isolated workspaces: {workspaces}", flush=True)
    summary = {"model": args.model, "reasoning": args.reasoning,
               "track": "host-qualification" if args.smoke_only else track,
               "case_timeout_seconds": args.timeout, "workspaces": str(workspaces),
               "plan": {"cases": [case["id"] for case in selected] if variants else [],
                        "variants": list(variants)}, "smoke": {"status": "NOT RUN"}, "cases": {}}
    if variants:
        summary["archives"] = {"previous_sha256": args.baseline_sha256 or PREVIOUS_HASH,
                               "candidate_sha256": args.candidate_sha256}
        if args.include_excellence_ii:
            summary["archives"]["excellence_ii_sha256"] = EXCELLENCE_II_HASH
    save_summary(report, summary)
    smoke_case = make_smoke()
    smoke = run_case(args, workspaces / smoke_case["id"], report, smoke_case, "smoke", 45)
    summary["smoke"] = smoke
    save_summary(report, summary)
    print("tool smoke", smoke, flush=True)
    if smoke["status"] == "PASS":
        # Finish the ordinary arm before populating any sibling workspace with a skill.
        for variant in variants:
            for case in selected:
                outcome = run_case(args, workspaces / case["id"] / variant, report / case["id"],
                                   case, variant, args.timeout)
                summary["cases"].setdefault(case["id"], {})[variant] = outcome
                save_summary(report, summary)
                print(case["id"], variant, outcome, flush=True)
    complete = smoke["status"] == "PASS" and all(
        outcome["status"] == "PASS"
        and (track != "explicit" or outcome["generator_success_observed"])
        and (variant != "ordinary" or outcome["activation"] == "NOT RUN")
        for comparison in summary["cases"].values() for variant, outcome in comparison.items()
    )
    return 0 if complete else 2


if __name__ == "__main__":
    raise SystemExit(main())
