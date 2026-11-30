# Document Excellence III verification

## Baseline

On 1 December 2026, the local branch `dev/visual-intelligence`, remote branch and open [PR #2](https://github.com/apollogens/KMDStudio/pull/2) all pointed to `aab6385a734dd5055fd7fa71709d5b9cf5d99091`. The worktree contained four local PPTX deletions, untracked user files and an existing stash. The baseline ran from `git archive HEAD` in an ignored directory. On macOS ARM64 26.6.1 (25G76), CPython 3.11.18 passed all 73 tests. The site-disabled clean-package check passed, including regeneration against the retained PowerPoint files. The baseline portable ZIP was 106,226 bytes across 40 canonical skill files. All five jobs in the exact-head [PR workflow run](https://github.com/apollogens/KMDStudio/actions/runs/46472664661) succeeded.

The retained Word pages establish several concrete starting observations. A Cooler Route page 4 uses a four-line heavy lead and sets the first bullet close to the table's closing rule. The Edge of the Water page 5 preserves the whole artwork but repeats its earlier text-and-image format with the sides exchanged. Python Classes page 5 has an editable writing area and readable Russian text, with the recap close to its folio. The booking benchmark has strong retrieval of dates and cost. Its restraint gives a different reference point for the proposal. [Baseline Word evidence](../artifacts/document-excellence-ii)

| Classification | Baseline evidence |
| --- | --- |
| Product presentation | The README leads with engineering milestone status and mixes showcase selection with archived verification evidence. |
| Designer or authoring decision | Some interior pages give multi-line leads more weight than their content warrants. Paired figures reuse an alternating image-and-text layout. |
| Composition or generator limitation | The baseline renders show tight table-to-list spacing and limited native information graphic choices. Each needs a matched brief or code-path check before attributing it to the generator. |
| Font availability | The previous report records Word substitution in an open session and expiry of the temporary registrations. Its portable edition was reviewed separately. |
| Skill retrieval and autonomous model decisions | No completed matched pilot provides evidence to assign a model or retrieval failure. |
| Rendering and authoring evaluation | Word verification requires a qualified Office host. A separately authorized standalone CLI with working local tool access has yet to be established for the pilot. |

## Showcase review protocol

The review uses the following anchors, recorded before candidate inspection. For each category, start with the listed observations and assign a whole-number score on the weighted scale. An excellent result meets the entire anchor with at most small defects. A sound result supports the task with visible friction or an inconsistent passage. A poor result obscures the task or fails repeatedly. Preserve page order within a document. Copy complete rendered page sets into neutral folders, randomize the set order, and withhold the author and variant mapping until initial observations are recorded. Visible subject and language remain part of the task. Use the same renderer, page dimensions and display scale for matched editions. Inspect every page at full-page scale and dense regions at reading scale.

| Criterion | Maximum | Excellent | Sound | Poor |
| --- | ---: | --- | --- | --- |
| Composition and grid | 20 | Alignment, asymmetry and white space support the page role and anticipated reading path. | The grid is legible with isolated unresolved edges or empty areas. | Competing alignments, collisions, clipping or accidental voids disrupt reading. |
| Typography | 20 | Roles are distinct, long prose reads comfortably, and line endings, weights and glyphs are controlled. | Type is readable with occasional awkward wraps, overemphasis or weak role contrast. | Body, labels or symbols are hard to read, or heading and text roles collapse. |
| Information hierarchy | 20 | A reader finds the action, claim or start point quickly, then recovers the evidence and conditions. | The primary content is recoverable after a deliberate scan. | Important content is obscured, misleading or difficult to retrieve accurately. |
| Visual communication | 15 | Images, tables, graphics or typographic cues explain a meaningful relationship or support a specific task. | Visuals are relevant, with some duplication or modest decoding effort. | Visual elements confuse, misstate or distract from the task. |
| Multi-page rhythm | 15 | Page roles and transitions create an intentional sequence, with balanced density and clear navigation. | Sequence is usable, with some mechanical repetition or uneven density. | Pagination breaks essential grouping or pages lack an evident function. |
| Audience and stylistic suitability | 10 | Voice, register and format are coherent and specific to the reader's situation. | The treatment is appropriate with generic or slightly intrusive passages. | The visual style or reading demands conflict with the audience or purpose. |

The provisional acceptance threshold is 85/100 with no critical defect. Missing or misleading task content, clipping that affects interpretation, a broken reading sequence, lost native editability, an unapproved asset or a failed package check is critical. Visual review and mandatory fidelity and security checks are independent gates. For a proposal, native amounts, conditions and typographic landmarks can carry the full visual communication criterion. Scores are internal design judgments. Human owner acceptance remains a separate gate.

After the visual pass, verify the reader-task answers against the frozen source and brief. Regenerate through the canonical CLI using the same options, and compare the retained package. Run the independent DOCX package verifier. Inspect native heading order, meaningful table header cells, image descriptions, language and sequential XML order for side-by-side content. Screenshot review observes the visible sequence. Runtime assistive-technology behavior requires a separate Word accessibility check.

## Independent showcase results

One reviewer who did not author the documents inspected 28 final Word pages using randomized neutral sets and intact pagination. A later factual wording fix on the report was checked on both affected pages. The [showcase](../artifacts/showcase) retains native DOCX files, frozen sources, full pages, and receipts tying the checked packages to page hashes and observed Word faces.

| Document | Grid / 20 | Type / 20 | Hierarchy / 20 | Communication / 15 | Rhythm / 15 | Suitability / 10 | Total | Gate |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| A Doorway in the Rain | 18 | 19 | 19 | 14 | 14 | 9 | 93 | PASS |
| Читаем рельеф | 18 | 18 | 19 | 14 | 14 | 10 | 93 | PASS |
| Dispatch handoffs | 17 | 18 | 19 | 14 | 13 | 9 | 90 | PASS |
| Saturday Repair Table | 18 | 18 | 19 | 13 | 14 | 10 | 92 | PASS |
| A Doorway in the Rain, portable | 17 | 17 | 19 | 14 | 13 | 9 | 89 | PASS |
| Dispatch handoffs, automatic scale control | 17 | 18 | 19 | 11 | 13 | 9 | 87 | FAIL, graphic fidelity |

- **A Doorway in the Rain.** The seam sits outside the door under the canopy lip. The person waits beside the glass to the right of the door sweep. Visit A recorded two waits in nine crossings. Visit B recorded five waits in eleven crossings. The observations cannot attribute the difference to gusts. The opening, two-column comparison, annotated plan and final record create distinct page roles. Page 3 has a slight vertical stagger between its column headings. The portable edition keeps all six pages and the same readable sequence, with heavier interior headings and looser lower margins. [Publication](../artifacts/showcase/a-doorway-in-the-rain-pages) · [Portable edition](../artifacts/showcase/a-doorway-in-the-rain-portable-pages)
- **Читаем рельеф.** Side Б is steeper because 40 m of elevation change occurs in 100 m of horizontal travel, versus 250 m on side А. The corresponding gradients are 40% and 16%. The steepest segment of В–Г is a 50% descent between 200 and 240 m. The map, 11-row ledger, plotted profile and answer key agree. The numeric scale and direction remain readable. The process ends close to the ledger caption on page 3. Word used Arial for three checklist square glyphs on page 6. The rest of the lesson text used the requested Golos Text and Alumni Sans. [Learning guide](../artifacts/showcase/contour-reading-pages) · [Observed faces](../artifacts/showcase/contour-reading-word.json)
- **Dispatch handoffs.** Extend the staffed late window by two weeks and collect both timestamp series. Late West accounts for 13 of the 26 pilot misses. The 12-point difference in improvement is descriptive, with different starting rates and uncontrolled assignment and shipment mix. The recommendation and +15.0 pp are prominent. The page 4 transition from process to ledger is tight. [Analytical report](../artifacts/showcase/last-mile-handoff-pages)
- **Saturday Repair Table.** A decision is due on 29 January 2027 for a 20 February pilot with twelve places. GBP 120 + 110 + 120 + 70 reconciles to the GBP 420 cap. A repeat requires at least eight households, spending within the cap and resolution of all incidents. The host can decline unsuitable items at intake. The total uses the ordinary row weight, with the cap clear in the opening request. [Proposal](../artifacts/showcase/saturday-repair-table-pages)

### Matched bar comparison

The report control and candidate have identical editable text, captions, table grids and page counts. The only brief differences are the two omitted `bars.maximum` values in the control. Only `word/document.xml` changes between regenerated packages. Word rendered pages 1 and 4 byte-identically between editions. With the automatic scale, the late 98 and early 96 both drew 244-pixel bars in equal-width cells despite captions specifying a shared 0–100 scale. The fixed scale renders them at 239 and 234 pixels respectively. The fixed chart faithfully supports the cross-page comparison, with all numbers still editable. The four showcase subjects remain authored examples. [Automatic-scale control](../artifacts/showcase/evidence/bar-scale-auto) · [Fixed-scale evidence](../artifacts/showcase/last-mile-handoff-pages)

## Candidate checks

| Gate | Result |
| --- | --- |
| Reproduction, native Word and source fidelity | PASS. The four flagship DOCX files, Doorway fallback and chart control regenerated byte-identically through the normal CLI. A separate invocation of the independent DOCX verifier checked each package. Source checks included report and proposal arithmetic, exact ledger cells, lesson practice paragraphs and all editorial and proposal text. The 24 retained flagship and fallback page hashes match their Word receipts. The two retained chart-control pages match the inspected comparison. [Reproduction and receipts](../artifacts/showcase) |
| Accessibility | PARTIAL. The native headings, data table header rows, document language, descriptions and expected XML order were checked. The raster diagrams have native captions and supporting prose or exact data tables. Fixed-width tables and continuous columns need Word accessibility and assistive-technology testing in additional environments. [Microsoft Word accessibility guidance](https://support.microsoft.com/en-us/accessibility/word/make-your-word-documents-accessible-to-people-with-disabilities) |
| Structured regression, package and lint | PASS. CPython 3.11.18 ran 74 tests. Site-disabled clean packaging reproduced all seven frozen DOCX and four PPTX sizes and SHA-256 digests. The four PPTX references came from the Git archive to preserve working-copy deletions. The portable candidate is 106,481 bytes across 40 files. Ruff, pip dependency consistency and `git diff --check` passed. [Frozen regression digests](../artifacts/document-excellence-ii/regressions.sha256) |
| Scoped package security | PASS. The fixed scale accepts a bounded positive integer and rejects an insufficient maximum. The all-zero series with a fixed maximum yields no bar strokes. The existing paragraph border and inset constraints remain in place. The independent verifier rejects a document generated with different proportions. Verified images, internal relationship allowlists and DOCX path and content checks remain in force. A release-wide security audit remains NOT RUN. |
| Font availability and portability | PARTIAL. The current Word diagnostic repeats the seven-family, 21-face specimen. The independently checked fallback edition resolved Georgia and Calibri and retained six pages. This Word host also supplied the three square markers in Arial. Recipient Office environments remain unverified. Embedded-font feasibility is NOT RUN without a separately qualified recipient. [Type library and procedure](TYPE-LIBRARY.md) |
| Performance | PASS for measurements on the recorded host. Repeated baseline/candidate phase timing, Python allocation diagnosis, package sizes and warm Word rendering are available. [Measurement record](PERFORMANCE-DOCUMENT-EXCELLENCE-III.md) |
| Hosted CI and owner acceptance | Baseline hosted CI passed. Candidate CI is tracked on [PR #2](https://github.com/apollogens/KMDStudio/pull/2/checks). Human owner review is NOT RUN. |
| Production PDF | BLOCKED pending the existing containment qualification. Native Word QA exports were local diagnostic intermediates. |

## Portable bundle reproduction

Build the candidate from this checkout with Python 3.11.18 under the same site-disabled settings. Use a fresh output path.

```sh
mkdir -p .tools/document-excellence-iii
python3 -E -s -S -B tools/verify_bundle.py --build .tools/document-excellence-iii/candidate.zip
shasum -a 256 .tools/document-excellence-iii/candidate.zip
```

The measured archive had SHA-256 `fcd9b23f099e72c54933614617c31d87cf540f0cf1984f1c5eb6294654a70ee1`. Its contents are the 40 canonical skill files. The hosted check also compares the tracked PPTX artifacts. Local verification of the full check used the baseline Git bytes for those artifacts so the user's worktree deletions could remain intact.

## Standalone model evaluation

**BLOCKED** for host qualification. **NOT RUN** for the three-arm comparison, including the owner holdout. The last local trace, retained under ignored `.tools/eval-n146dh62/`, completed a turn in 18.93 seconds for `gpt-5.6-sol` at low reasoning. It recorded zero terminal commands and zero MCP calls. It failed the exact fixture-access task, so the runner created no comparison trials. A prior completed turn had one MCP resource event and no terminal commands. The records establish the missing local shell proof. The provider supplied no breakdown that isolates the cause inside the nested execution environment. [Historical smoke evidence](VERIFICATION-v0.4.0rc1.md#agent-evaluation)

From a separately authorized standalone terminal on a clean shell-enabled host, inspect the actual discoverable skill list for the ordinary arm. Confirm that there is no organization, account, plugin or ancestor path exposing KMDStudio. Choose one supported small model, fix its configuration and keep Word, verified font inventory, approvals and time budget constant. Use the following gate from the repository root.

```sh
python3 -E -s -B evals/run.py --codex "$(command -v codex)" \
  --model "$KMD_EVAL_MODEL" --reasoning low --smoke-only
```

A passed gate requires a successful shell command with the random fixture name and contents in the trace and the same exact final reply. The [matched pilot](../evals/README.md#document-excellence-iii-pilot) pins the [Document Excellence II archive](../artifacts/document-excellence-ii/kmdstudio-document-excellence-ii.zip) and the validated candidate bundle separately. It includes the existing `controlled-report-en` and `typography-handover-ru` natural requests and the new `explicit-workshop-capacity-en` exact-gated request. The capacity case supplies an explicit selection task and a fresh source. A local structural exercise passed with exact native table values and rejected a changed value. The separately sealed owner source remains outside implementation as an additional acceptance case. Retain status and bounded traces under the host's local retention policy. Record declared intent, actual generation command, completed artifacts, editable facts, package safety, anonymous visual scores, runtime, corrections and reported usage separately. [OpenAI skill evaluation guidance](https://developers.openai.com/blog/eval-skills)
