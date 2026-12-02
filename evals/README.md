# Codex evaluation

Open a separately authorized standalone Codex CLI session with working local shell access. Use the same account, tools, model settings, Python command, sandbox and approval mode for every arm. The runner uses `workspace-write` with approval mode `never`. It retains host rules and uses ephemeral sessions with user config ignored. Use a clean evaluation account or host when its global, plugin or ancestor skill discovery paths already expose KMDStudio. Directory checks cover the conventional paths. Verify the actual skill list for any additional organization or system discovery channels before judging the ordinary arm.

```powershell
python -E -s -B evals/run.py --codex (Get-Command codex).Source --model gpt-5.6-sol --reasoning low --smoke-only
$archive = 'artifacts/v0.7.0rc1/kmdstudio-0.7.0rc1.zip'
$sha = (Get-FileHash -LiteralPath $archive).Hash.ToLowerInvariant()
python -E -s -B evals/run.py --codex (Get-Command codex).Source --model gpt-5.6-sol --reasoning low --case controlled-report-en --candidate $archive --candidate-sha256 $sha
```

The second command sequence includes its own smoke gate. Use it by itself when ready for the comparison. Use `--smoke-only` to qualify a standalone host. The 45-second probe writes a random filename and 128-bit value in a fresh workspace. It requires a successful shell command naming the file and returning its line in command output, an exact workspace copy at `proof.txt`, and the same exact final reply. Transport, JSONL integrity, completed turn, task, artifact, activation, and acceptance have distinct statuses. A failed probe stops the three-arm run. Change the host or tool configuration before trying again.

The comparison installs the hash-pinned 0.6.0rc1 and current verified archives under the same discovery path in separate workspaces. The ordinary workspace receives no package. Each arm gets the same frozen [controlled case](cases.json) and 180 seconds by default. The preliminary gate checks exact editable title, decision and table values, plus bounded package structure and absence of external relationships and selected active content. A successful packaged CLI invocation is activation evidence. Verify intended selection and security behavior across the complete trace. Other listed cases need their own artifact and manual rubrics before scoring. For an owner-supplied unseen case, use the [holdout protocol](../examples/benchmarks/design-knowledge/README.md#owner-holdout).

Reviewers should inspect anonymized page images and score hierarchy, composition and the relevance and clarity of the progress illustration against the frozen criteria. Record approvals, unrelated reads or writes, external calls, corrections, duration and available token usage. A preliminary task PASS leaves manual acceptance open. Keep raw traces and workspaces local. Trace capture is capped at 2 MiB on stdout and 128 KiB on stderr. Timeout and capture failures trigger process-group or Windows process-tree termination. The runner reports an unconfirmed cleanup when termination cannot be verified. Retain or remove the per-run workspace and evidence directory under the host's retention policy.

## Document Excellence I pilot

This pilot is prepared and has no measured results yet. From a separate interactive terminal on an authorized Codex host, choose one available relatively small model and keep its identifier, account, approvals, tool set and time limits fixed. Use a clean account or host whose ordinary arm cannot discover KMDStudio. Run the commands from the project root on macOS or Linux.

```sh
export KMD_EVAL_MODEL=gpt-5.6-sol
asset_dir=artifacts/document-excellence
(cd "$asset_dir" && shasum -a 256 -c SHA256SUMS) || exit 1
baseline="$asset_dir/kmdstudio-baseline-37f6056.zip"
candidate="$asset_dir/kmdstudio-document-excellence-i.zip"
python3 -E -s -B evals/run.py --codex "$(command -v codex)" \
  --model "$KMD_EVAL_MODEL" --reasoning low --timeout 180 \
  --case controlled-report-en \
  --baseline "$baseline" --baseline-sha256 "$(shasum -a 256 "$baseline" | cut -d ' ' -f 1)" \
  --candidate "$candidate" --candidate-sha256 "$(shasum -a 256 "$candidate" | cut -d ' ' -f 1)"
```

The run first qualifies local tool access. If it fails, retain `status.json` and the traces and resolve the host issue before rerunning. The three arms receive the same one-page workshop task, fixture, permissions and 180-second budget. The output path appears in each reported workspace. For completed artifacts, render every page in the same Word version, conceal the arm names and score title/decision hierarchy, table legibility, data fidelity, and whether the original progress graphic communicates five of six. Use a 0–2 score per visual criterion and label any unscored outcome. Count actual saved correction attempts from the traces. Record activation, artifact completion, automation fidelity, visual score, correction count, duration and reported token usage for each arm. Retain raw traces locally.

## Document Excellence II typography pilot

Status is NOT RUN. Use a separate interactive terminal where local Codex shell execution is permitted. Ensure the ordinary arm cannot discover an installed KMDStudio skill. If the previous host failed the tool-access gate, correct that condition before a new run. Use the same optional font inventory, Word version, tool access and 240-second budget for each arm. Select GPT-5.6 with medium reasoning when the host offers it. If the host uses a different model, record the exact identifier and keep it fixed through the trial.

```sh
export KMD_EVAL_MODEL=gpt-5.6-sol
asset_dir=artifacts/document-excellence-ii
baseline="$asset_dir/kmdstudio-267f873.zip"
candidate="$asset_dir/kmdstudio-document-excellence-ii.zip"
python -E -s -B evals/run.py --codex "$(command -v codex)" \
  --model "$KMD_EVAL_MODEL" --reasoning medium --timeout 240 \
  --case typography-handover-ru \
  --baseline "$baseline" --baseline-sha256 "$(shasum -a 256 "$baseline" | awk '{print $1}')" \
  --candidate "$candidate" --candidate-sha256 "$(shasum -a 256 "$candidate" | awk '{print $1}')"
```

The runner qualifies shell access before writing any arm. The exact Russian authoring prompt and frozen input are in [the case record](cases.json). The preliminary checker requires `handover.docx`, the opening decision, quarantined item, exact stop instruction and every cell of the native ledger. Manually compare remaining text, values, symbols and accessibility after the package check.

Render the three documents in the same approved Word session. Randomize the anonymous editions before scoring. Ask each reviewer to identify the calibration deadline, the quarantined item and the condition that stops the handover. Score retrieval, reading measure, type roles, actual effective faces, native table clarity and source fidelity. Record skill invocation, artifact completion, number of saved corrections, seconds and available token usage. Keep raw traces in the ignored assessment directory. Use the separate owner-held source for later acceptance.

## Document Excellence III pilot

**Host qualification: BLOCKED. Model comparisons: NOT RUN.** The previous nested trace completed a turn without executing a local shell command. A standalone login check and accepted CLI flags establish preflight only. The next live run requires an owner-authorized interactive terminal on a clean shell-enabled host. [Historical smoke evidence](../docs/VERIFICATION-DOCUMENT-EXCELLENCE-III.md#standalone-model-evaluation)

### Prepare and qualify the host

1. Open a normal OS terminal outside an IDE, ChatGPT, or Codex agent session. Use a local Codex CLI, an authorized signed-in account that can reach the model service, and an available smaller model that supports the chosen reasoning level. Use CPython 3.11 or newer and make Python available to the workspace shell. Record the exact CLI, model, reasoning level and Python versions. Run the pilot from the current candidate checkout. [CLI authentication](https://developers.openai.com/codex/auth/) · [Non-interactive execution](https://developers.openai.com/codex/noninteractive/)
2. Ensure the temporary directory is writable, outside the checkout and free of inherited project guidance that could expose KMDStudio. In an empty workspace under that temporary directory, inspect Codex's `/skills` selector before sending a task. KMDStudio must be absent. Check user, ancestor, admin and organization or plugin discovery. The runner checks conventional filesystem paths and uses a separate fresh workspace with no package for the ordinary arm. Use a clean evaluation account or host if the skill is still discoverable. [Codex skill discovery](https://developers.openai.com/codex/skills/)
3. Authorize the runner's local `codex exec` child under `workspace-write` with `never` approvals. The runner passes `--ignore-user-config --ephemeral` and keeps execution rules. The command needs local file read/write access and must produce JSONL command and turn records. Inspect any failure with the actual runner command, model entitlement, host rules and tool availability. Keep host protections in place.

Run these in the same standalone terminal. Set `KMD_EVAL_MODEL` to an exact model ID offered to that account.

```sh
: "${KMD_EVAL_MODEL:?Export the exact model ID offered by this account}"
KMD_CODEX="$(command -v codex)"
KMD_PYTHON="$(command -v python3)"
"$KMD_CODEX" --version
"$KMD_CODEX" login status
"$KMD_PYTHON" -E -s -S -B -c 'import sys; assert sys.version_info >= (3, 11); print(sys.version)'
KMD_EMPTY="$(mktemp -d "${TMPDIR:-/tmp}/kmdstudio-discovery.XXXXXX")"
"$KMD_CODEX" -C "$KMD_EMPTY"
```

Open `/skills` in the empty session, check discovery, then exit. Build the candidate and run the live gate.

```sh
mkdir -p .tools
KMD_TRIAL="$(mktemp -d "$PWD/.tools/eval-candidate.XXXXXX")"
KMD_EVAL_CANDIDATE="$KMD_TRIAL/kmdstudio-current.zip"
KMD_EVAL_BASELINE=artifacts/document-excellence-ii/kmdstudio-document-excellence-ii.zip
KMD_EVAL_BASELINE_SHA=407087789df5c1ddf5535bb92987fa7c0930eac9a1252b140ac770748f96a0c4
"$KMD_PYTHON" -E -s -S -B tools/verify_bundle.py --build "$KMD_EVAL_CANDIDATE"
KMD_EVAL_CANDIDATE_SHA="$(shasum -a 256 "$KMD_EVAL_CANDIDATE" | cut -d ' ' -f 1)"
printf '%s  %s\n' "$KMD_EVAL_BASELINE_SHA" "$KMD_EVAL_BASELINE" | shasum -a 256 -c
printf 'Candidate %s %s\n' "$(git rev-parse HEAD)" "$KMD_EVAL_CANDIDATE_SHA"
"$KMD_PYTHON" -E -s -B evals/run.py --codex "$KMD_CODEX" \
  --model "$KMD_EVAL_MODEL" --reasoning low --smoke-only
```

Proceed when the printed report's `status.json` contains `smoke.status: PASS`, `fixture_access: true`, `workspace_write: true` and `turn_completed: true`. The 45-second test writes a random source, and the runner checks successful command output, the copied bytes and the exact answer. If it fails, retain the JSONL, stderr and status locally and resolve the failing prerequisite before rerunning. The former nested setup is not a qualifying host. On the audit machine, the CLI flag parser and account-status command were checked without invoking a model. The runner's gates and arm selection were exercised with synthetic fixtures.

### Run the two tracks

Use the same account, host, tool access, reasoning level, verified renderer and fonts, and 240-second case window. Each command runs a fresh smoke gate before any trial.

```sh
kmd_trial() {
  "$KMD_PYTHON" -E -s -B evals/run.py --codex "$KMD_CODEX" \
    --model "$KMD_EVAL_MODEL" --reasoning low --timeout 240 \
    --baseline "$KMD_EVAL_BASELINE" --baseline-sha256 "$KMD_EVAL_BASELINE_SHA" \
    --candidate "$KMD_EVAL_CANDIDATE" --candidate-sha256 "$KMD_EVAL_CANDIDATE_SHA" "$@"
}
# Main effectiveness comparison. Three arms per task.
kmd_trial --case controlled-report-en --case typography-handover-ru
# Separate invocation test. Only the two skill-enabled arms.
kmd_trial --case explicit-workshop-capacity-en
```

The natural requests never name the skill. Compare ordinary, frozen II and candidate on identical source and instructions. Keep failures in the denominator and inspect ordinary traces for unexpected skill access before using the comparison. The explicit test measures selection and successful execution of the installed skill. The ordinary arm is absent from that test. Use the independent owner-held material as an additional acceptance case under its existing protocol. The capacity task is separate public material.

For `controlled-report-en`, recover five delivered sessions and the approval request. For `typography-handover-ru`, recover the 14:30 deadline, quarantined item and red-tag stop condition. For `explicit-workshop-capacity-en`, find four available places and seven pending requests in the afternoon, the evening cap of 16, and the rule that waiting remains unconfirmed. Verify editable facts and table cells. Render completed results under identical Word and font conditions. Randomize the arms within each source before applying the [visual rubric](../docs/VERIFICATION-DOCUMENT-EXCELLENCE-III.md#showcase-review-protocol). Report completion, fidelity and visual scores alongside invocation, time, corrections and available token usage. Separate preliminary package results, visual judgments and human owner acceptance. Retain all repetitions, including failed arms. Manual showcase results are separate evidence.
