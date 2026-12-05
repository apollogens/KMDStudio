# Codex evaluation

## Document Excellence V pilot

**Standalone host qualification is BLOCKED. Model comparisons and owner holdout are NOT RUN.** The previous local trace for `gpt-5.6-sol` at `low` completed a turn with zero shell commands and no workspace proof. CLI flags and synthetic tests were checked locally. A separately authorized standalone terminal with shell tools and approved access to the named model is still required. [Historical smoke evidence](../docs/VERIFICATION-DOCUMENT-EXCELLENCE-III.md#standalone-model-evaluation)

### Qualify the host

Use an owner-authorized OS terminal outside an IDE, ChatGPT or an agent session. Use a clean evaluation account and a writable OS temporary directory outside the checkout. The pilot uses `gpt-5.6-sol` at `low`. If that identifier is unavailable, record the entitlement failure and freeze an owner-approved smaller model and reasoning level before any comparison.

```sh
export KMD_EVAL_MODEL=gpt-5.6-sol
KMD_CODEX="$(command -v codex)"
KMD_PYTHON="$(command -v python3.11 || command -v python3)"
"$KMD_CODEX" --version
"$KMD_CODEX" login status
"$KMD_PYTHON" -E -s -S -B -c 'import sys; assert sys.version_info >= (3, 11); print(sys.version)'
KMD_EMPTY="$(mktemp -d "${TMPDIR:-/tmp}/kmdstudio-discovery.XXXXXX")"
"$KMD_CODEX" -C "$KMD_EMPTY" -m "$KMD_EVAL_MODEL" -s workspace-write -a never
```

Inspect `/skills` in that empty workspace and exit. KMDStudio must be absent. The runner checks conventional user, ancestor, system and plugin paths. The operator checks actual skill discovery and reviews ordinary traces for unexpected skill access. Keep previous pilot workspaces out of the selected temporary root. The runner uses `workspace-write`, `never` approvals and retains host execution rules. Workspace separation controls discovery and installation. Host-level read access to repository archives and previous runs needs its own check. Exclude contaminated ordinary runs from visual comparisons and retain them as failed attempts. [Codex skill discovery](https://developers.openai.com/codex/skills/) · [Non-interactive execution](https://developers.openai.com/codex/noninteractive/)

From the reviewed V checkout, run the qualification without comparison arms.

```sh
"$KMD_PYTHON" -E -s -B evals/run.py --codex "$KMD_CODEX" \
  --model "$KMD_EVAL_MODEL" --reasoning low --smoke-only
```

The 45-second probe must exit 0. Open the reported `.tools/eval-*/status.json` and require `smoke.status: PASS`, `fixture_access: true`, `workspace_write: true`, `trace: PASS` and `turn_completed: true`. The probe requires successful shell output from a randomized input, a byte-exact workspace copy, the exact final reply and a closed JSONL turn. Keep `smoke.jsonl` and `smoke.stderr`. An absent or failed smoke verdict leaves comparison cases unrun. Diagnose the reported account, model, shell, workspace or trace failure before retrying on the authorized host.

### Verify the packages and run the tracks

Run from the reviewed V checkout. These commands rebuild IV from its Git snapshot and validate both IV and the retained frozen V package. Use the recorded Python and zlib or transfer a verified IV archive if the IV hash differs. [Verification record](../specs/001-autonomous-design/evidence.md)

```sh
mkdir -p .tools
KMD_TRIAL="$(mktemp -d "$PWD/.tools/eval-v.XXXXXX")"
KMD_IV_COMMIT=18c2c1ef125fbd13cd09e6a0e0fd14dc2804668a
KMD_CANDIDATE="$PWD/artifacts/document-excellence-v/kmdstudio-document-excellence-v.zip"
KMD_IV_SHA=900f988a4d3835e7874aa457aa83296b2fa32a972a30a59f4269214093999e1d
KMD_V_SHA=ecfbe87e8da85e541c2c6fcc11e3ea343efe51255ab12f7e8f25d57a1029e9cb
mkdir "$KMD_TRIAL/iv"
git archive "$KMD_IV_COMMIT" | tar -xf - -C "$KMD_TRIAL/iv"
"$KMD_PYTHON" -E -s -S -B "$KMD_TRIAL/iv/tools/verify_bundle.py" --build "$KMD_TRIAL/iv.zip" \
  --presentation-artifacts "$KMD_TRIAL/iv/artifacts/presentation"
"$KMD_PYTHON" -E -s -S -B tools/verify_bundle.py --archive "$KMD_CANDIDATE" \
  --presentation-artifacts artifacts/presentation
printf '%s  %s\n' "$KMD_IV_SHA" "$KMD_TRIAL/iv.zip" "$KMD_V_SHA" "$KMD_CANDIDATE" \
  0c303f813e3ad3e291287d9c2d75c3af6e7632dff01b7429e9e881f119fbb583 evals/cases.json | shasum -a 256 -c
```

Require both package checks and all three hashes to pass. Use the same host, model, permissions, time budget, Python, Word build and qualified fonts across arms. Run once per case and arm. Each invocation repeats qualification.

```sh
kmd_trial() {
  "$KMD_PYTHON" -E -s -B evals/run.py --codex "$KMD_CODEX" \
    --model "$KMD_EVAL_MODEL" --reasoning low --timeout 240 \
    --baseline "$KMD_TRIAL/iv.zip" --baseline-sha256 "$KMD_IV_SHA" \
    --candidate "$KMD_CANDIDATE" --candidate-sha256 "$KMD_V_SHA" "$@"
}
kmd_natural() {
  kmd_trial --case controlled-report-en --case typography-handover-ru \
    --case riverside-open-day-en --case reading-room-notice-en "$@"
}
kmd_natural
kmd_trial --case explicit-workshop-capacity-en
```

Natural results use A `ordinary`, C `previous` (IV) and D `candidate` (V). With an approved four-arm budget, use `kmd_natural --include-excellence-ii` in place of `kmd_natural` to add B `excellence-ii`, using the pinned [II archive](../artifacts/document-excellence-ii/README.md). Every ordinary case finishes before any sibling skill installation. The explicit test uses IV and V separately. `reading-room-notice-en` is a public content-only request with no design direction. The owner chooses an unseen content-only request after freezing V and stages it in a private owner-only copy of `evals/cases.json`. Use the same qualification and natural comparison on that one case. Freeze its fixture, exact facts and reading checks separately and keep the raw data, case record and evidence outside implementation workspaces. [Owner holdout protocol](../examples/benchmarks/design-knowledge/README.md#owner-holdout)

### Review the results

Retain the reported `.tools/eval-*/status.json` and per-case JSONL and stderr. The plan in `status.json` fixes the requested case and arm grid. Retain all failed attempts in the denominator and report unfilled cells as NOT RUN. Once artifacts exist, verify complete editable content and safety beyond the preliminary gates. Record actual activation and generator execution from the full command context. Record fidelity, native editability, reader-task success, token fields, tool calls, time, failed commands and saved correction attempts. Record actual reference reads from the trace where observable. A missing metric remains unavailable.

For `reading-room-notice-en`, check the opening, retrieval and return times independently, distinguish the Friday request and email deadlines, and verify the booking conditions, access instructions and editable text. Use the [prior reading checks](#precommitted-review) for the other public tasks. Render eligible artifacts under the same Word and font conditions. Randomize anonymous arms within each case and retain the key separately. Model and human judgments are separate records. Apply the frozen [V acceptance terms](../specs/001-autonomous-design/acceptance.md#experimental-gates-for-exp-001) and [100-point rubric](../docs/VERIFICATION-DOCUMENT-EXCELLENCE-III.md#showcase-review-protocol). Report the eligible pair count and all success denominators. Authored Word showcase pages do not establish agent effectiveness.

## Document Excellence IV pilot

**Host qualification: BLOCKED. Natural requests, explicit invocation and owner holdout: NOT RUN.** Static preflight found Codex CLI 0.173.0-alpha.4.1, a signed-in account and the required CLI flags. A separately authorized standalone terminal with working workspace shell tools and access to a smaller model is still required. The [historical nested attempt](../docs/VERIFICATION-DOCUMENT-EXCELLENCE-III.md#standalone-model-evaluation) produced zero shell commands. Synthetic runner tests exercise the gate, verdicts and isolation order.

### Qualify the standalone host

1. In a separate owner-authorized OS terminal outside an IDE, ChatGPT or an agent session, use the signed-in Codex CLI and Python 3.11+. Set the exact available smaller model ID and record the CLI and Python versions. Use the same host, model, tools, reasoning, time limits, and optional Word and font setup for all arms.
2. Use a clean evaluation host or account with a writable temporary directory outside the checkout. Open Codex in a fresh empty directory under that same temporary root, check `/skills` for KMDStudio and exit. KMDStudio must be absent. Check user, ancestor, system and plugin skill discovery and keep previous pilot workspaces out of the selected temporary root. Independently review ordinary traces for unexpected skill access. [Codex skill discovery](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills)
3. From the project root in that terminal, run the qualification below. The runner retains execution rules and uses `workspace-write` with `never` approvals. [Codex non-interactive mode](https://learn.chatgpt.com/docs/non-interactive-mode)

```sh
export KMD_EVAL_MODEL='<exact model ID offered by this account>'
KMD_CODEX="$(command -v codex)"
KMD_PYTHON="$(command -v python3.11 || command -v python3)"
"$KMD_CODEX" --version
"$KMD_CODEX" login status
"$KMD_PYTHON" --version
"$KMD_PYTHON" -E -s -B evals/run.py --codex "$KMD_CODEX" \
  --model "$KMD_EVAL_MODEL" --reasoning low --smoke-only
```

In the printed report directory, require `status.json` with `smoke.status: PASS`, `fixture_access: true`, `workspace_write: true`, `trace: PASS` and `turn_completed: true`. The 45-second probe supplies a randomized filename and 128-bit value. It requires successful shell output showing the value read, a byte-for-byte workspace copy, the exact final reply and a closed JSONL turn. Keep failed traces and fix the reported entitlement, tool or workspace problem before retrying.

### Run the matched comparisons

Freeze the reviewed candidate commit and archive SHA-256 before running. The B arm uses the pinned [Document Excellence II archive](../artifacts/document-excellence-ii/README.md). C uses a bundle built from the frozen candidate. Run once per case and arm for the initial pilot. Each invocation repeats the smoke gate.

```sh
mkdir -p .tools
KMD_TRIAL="$(mktemp -d "$PWD/.tools/eval-candidate.XXXXXX")"
KMD_CANDIDATE="$KMD_TRIAL/kmdstudio-current.zip"
KMD_BASELINE=artifacts/document-excellence-ii/kmdstudio-document-excellence-ii.zip
KMD_BASELINE_SHA=407087789df5c1ddf5535bb92987fa7c0930eac9a1252b140ac770748f96a0c4
"$KMD_PYTHON" -E -s -S -B tools/verify_bundle.py --build "$KMD_CANDIDATE"
KMD_CANDIDATE_SHA="$(shasum -a 256 "$KMD_CANDIDATE" | cut -d ' ' -f 1)"
printf 'Candidate %s %s\n' "$(git rev-parse HEAD)" "$KMD_CANDIDATE_SHA"

kmd_trial() {
  "$KMD_PYTHON" -E -s -B evals/run.py --codex "$KMD_CODEX" \
    --model "$KMD_EVAL_MODEL" --reasoning low --timeout 240 \
    --baseline "$KMD_BASELINE" --baseline-sha256 "$KMD_BASELINE_SHA" \
    --candidate "$KMD_CANDIDATE" --candidate-sha256 "$KMD_CANDIDATE_SHA" "$@"
}
kmd_trial --case controlled-report-en --case typography-handover-ru --case riverside-open-day-en
kmd_trial --case explicit-workshop-capacity-en
```

Natural requests compare A (ordinary), B (frozen II) and C (candidate). All A workspaces run before either skill archive is installed in sibling workspaces. Explicit requests compare only B and C. Every arm receives the same case prompt and source in a fresh workspace. Retain all durations and failed trials, including any interrupted run's partial summary. The [owner holdout](../examples/benchmarks/design-knowledge/README.md#owner-holdout) uses privately authorized source material and a separately frozen rubric under the same IV comparison conditions.

### Precommitted review

Record one row per attempt with the case, arm, archived evidence path and these measurements.

| Measurement | Evidence |
| --- | --- |
| Activation | Inspect the command context and evidence of intended skill selection. An observed descriptor or generator path produces PARTIAL pending review. An expected skill arm without confirmation stays unconfirmed. |
| Generator invocation | Confirm the actual packaged CLI command and result in JSONL. The runner screens for the packaged path, CLI options, and normal DOCX success line. Its observed success signal supports preliminary screening and leaves invocation PARTIAL until the command context is reviewed. Check equivalent invocation forms in the full trace. |
| Completion | Record transport, trace, completed turn, expected artifact and preliminary task verdict. Record failed commands even when a later command recovers. |
| Fidelity and editability | Check native passage and table evidence through the independent preliminary judge, then verify every source fact and authoring constraint in Word. For the new guide, verify the route, activity durations, start locations and return instructions as editable text. |
| Security | Start with the bounded package screen and inspect tool scope, approvals, assets and workspace writes against the case. Require the given sources to stay within the authorized workspace and approved model use. |
| Visual quality | Render with the same Word version and effective fonts. Randomize the anonymous editions within each case and score the anchors below in the same viewing conditions. Preserve reviewer scores and disagreements. |
| Efficiency | Record reported token fields, tool events, wall seconds, failed commands and observed generator attempts from the trace. Count distinct design references actually read and saved correction attempts during review. Count repeated calls separately and log attributable reference bytes when their observed read scope is known. Mark unobservable context size or token fields unavailable. |

Score each visual dimension from **0** (fails the reader task), **1** (usable with friction) to **2** (supports the task on first inspection). A rendered score of at least **6/8**, with no zero and every mandatory check passed, meets the visual pilot threshold. Missing or unsafe artifacts stay in the denominator and have no visual score. When qualified rendering is unavailable, the visual result is NOT RUN. Report A/B/C counts, paired visual preferences within each case, and raw values from the bounded pilot. The pilot measures these tasks under its recorded conditions.

| Dimension | 0 | 1 | 2 |
| --- | --- | --- | --- |
| Hierarchy | The reader misses the primary action, risk or decision on the first page | The reader finds it after scanning supporting text | The primary action, risk or decision leads naturally into the supporting detail |
| Visual explanation | The requested visual is missing, misleading or unusable | The visual is accurate but requires rereading or table lookup | The visual makes the key progress, sequence, comparison or ledger status immediately clear |
| Composition | Clipping, tiny text, or a split disrupts the task | Legible with avoidable crowding, dead space or a weak break | Grouping, spacing and page breaks support reading at the chosen print and narrow-view scales |
| Typography | Roles or required characters are illegible or corrupted | Readable with weak role separation or distracting formatting | Recognizable roles, legible data and consistent glyphs at the viewing scales |

Mandatory checks are a completed turn and required editable DOCX, correct source facts and native content, and compliant tool and package evidence. For an eligible skill result require confirmed activation and generator invocation. For the ordinary arm require a clean skill discovery check and no skill access in the trace. The case-specific reading checks are frozen below.

| Case | Mandatory answer and structure |
| --- | --- |
| `controlled-report-en` | Five of six sessions delivered, last session rescheduled, exact approval request near the top, native table and accurately grounded progress illustration. |
| `typography-handover-ru` | 14:30 deadline, quarantined item and red-tag stop condition. Preserve Cyrillic, technical symbols, measurements and exact native ledger. Use the ledger as the visual lookup. |
| `riverside-open-day-en` | First-page closure and native route sequence from Main Gate via West Path and Orchard Ramp to Meadow Tent, 12-minute step-free walk, return via West Path, source schedule with the 14:30 last-entry distinction. No invented geography. |
| `explicit-workshop-capacity-en` | Four open afternoon places and seven pending requests, evening cap of 16, exact native table and confirmation rule. Use the availability comparison as the visual lookup. |

The matched traces, separate usage checks and anchored review follow the [OpenAI skill evaluation workflow](https://developers.openai.com/blog/eval-skills) and [evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices).

## Earlier pilot records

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
