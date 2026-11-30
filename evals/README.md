# Codex evaluation

Open a separately authorized standalone Codex CLI session with working local shell access. Use the same account, tools, model settings, Python command, sandbox and approval mode for every arm. The runner uses `workspace-write` with approval mode `never`. It retains host rules and uses ephemeral sessions with user config ignored. Use a clean evaluation account or host when its global, plugin or ancestor skill discovery paths already expose KMDStudio. Directory checks cover the conventional paths. Verify the actual skill list for any additional organization or system discovery channels before judging the ordinary arm.

```powershell
python -E -s -B evals/run.py --codex (Get-Command codex).Source --model gpt-5.6-sol --reasoning low --smoke-only
$archive = 'artifacts/v0.7.0rc1/kmdstudio-0.7.0rc1.zip'
$sha = (Get-FileHash -LiteralPath $archive).Hash.ToLowerInvariant()
python -E -s -B evals/run.py --codex (Get-Command codex).Source --model gpt-5.6-sol --reasoning low --case controlled-report-en --candidate $archive --candidate-sha256 $sha
```

The second command sequence includes its own smoke gate. Use it by itself when ready for the comparison. Use `--smoke-only` to qualify a standalone host. The 45-second probe writes a random filename and 128-bit value in a fresh workspace. It requires a successful shell command naming the file and returning the value in command output, followed by an exact final reply. Transport, JSONL integrity, completed turn, task, artifact, activation, and acceptance have distinct statuses. A failed probe stops the three-arm run. Change the host or tool configuration before trying again.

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

Host qualification is BLOCKED and comparative evaluation is NOT RUN. The [verification record](../docs/VERIFICATION-DOCUMENT-EXCELLENCE-III.md#standalone-model-evaluation) records the unmet shell-access gate. Open a separately authorized standalone terminal with confirmed local tool access and with KMDStudio absent from the ordinary arm's discovery paths. Set `KMD_EVAL_MODEL` to an available small model. Set `KMD_EVAL_CANDIDATE` and `KMD_EVAL_CANDIDATE_SHA256` to the verified candidate archive and digest. Use the same model, reasoning level, host, verified fonts and 240-second case budget for the three arms.

```sh
baseline=artifacts/document-excellence-ii/kmdstudio-document-excellence-ii.zip
baseline_sha=407087789df5c1ddf5535bb92987fa7c0930eac9a1252b140ac770748f96a0c4
python3 -E -s -B evals/run.py --codex "$(command -v codex)" \
  --model "$KMD_EVAL_MODEL" --reasoning low --timeout 240 \
  --case controlled-report-en \
  --case typography-handover-ru \
  --case explicit-workshop-capacity-en \
  --baseline "$baseline" --baseline-sha256 "$baseline_sha" \
  --candidate "$KMD_EVAL_CANDIDATE" --candidate-sha256 "$KMD_EVAL_CANDIDATE_SHA256"
```

Run the pilot with all three cases after the host is ready. `--smoke-only` is available for qualifying the host without spending a comparison budget. The comparison stops after failed local-tool proof or after a case returns an incomplete arm. Keep failed traces and, once the smoke passes, run an unexecuted case separately if a preceding case stopped the batch. Use the same `--case` options for any independent repetitions and report the full distribution of outcomes.

The two existing cases use natural requests. The new frozen `explicit-workshop-capacity-en` case explicitly requests the skill and has no prior measured result. The ordinary arm receives the identical request with no skill installed. Score artifact completion and source fidelity for every arm. Score explicit selection and CLI execution for skill-enabled arms, and verify skill isolation for the ordinary arm. The public capacity task is independent of the separately sealed owner holdout.

For `controlled-report-en`, recover five delivered sessions and the approval request at a glance. For `typography-handover-ru`, recover the 14:30 deadline, quarantined item and red-tag stop condition. For `explicit-workshop-capacity-en`, find four available places and seven pending requests in the afternoon, the evening cap of 16, and the rule that waiting remains unconfirmed. Verify that the exact decision, confirmation rule, header row and every data cell stay editable. Check the original source for the rest of the facts and flag graphics that conflate requests with bookings. Render all completed results under identical Word and font conditions. Score with the fixed [visual rubric](../docs/VERIFICATION-DOCUMENT-EXCELLENCE-III.md#showcase-review-protocol). Keep these results distinct from manually authored showcase review.
