# Document Excellence IV

Document Excellence IV covers portfolio documentation, first-run DOCX generation,
evaluation reliability and measured Word layout. The portable skill version is
`0.7.0rc1`. The development branch also carries the previously verified editable
PowerPoint backend.

## Baseline and acceptance plan

On 4 December 2026 (Europe/Moscow), local `dev/visual-intelligence`, the remote branch
and [PR #2](https://github.com/apollogens/KMDStudio/pull/2) all pointed to
`042c814d9d8e1be549b18acee5be17e5a2495684`. An isolated Git archive passed all 78
tests on CPython 3.11.18 ARM64 and reproduced the tracked Office artifacts. All five
[hosted jobs for that revision](https://github.com/apollogens/KMDStudio/actions/runs/46777801974)
passed. The working copy already held four local PPTX deletions, untracked user
files and a stash. Verification uses tracked reference bytes in an isolated
directory.

| Priority | Acceptance evidence |
| --- | --- |
| First successful DOCX | Both READMEs give the same no-install workflow, language switch, visual evidence, editable examples and limits. A fresh checkout runs the documented brief through the standard-library CLI. |
| Autonomous evaluation | Verify the standalone shell host before opening either comparison track. Keep activation, generation, completion and artifact evidence distinct. Freeze the task and visual anchors before judging. |
| Layout and architecture | Change only a demonstrated seam, compare the same source, verify the editable content independently, and inspect Word renders when available. |
| Compatibility | Reproduce all eleven frozen outputs and the five showcase editions. Re-run the portable bundle and preserve the five hosted jobs. |

PPTX feature work remains deferred. Production PDF remains blocked pending
qualification of the renderer and descendant-process containment. Human
acceptance, distribution terms and stable release are separate owner decisions.

## Onboarding

The root [English README](../README.md) and [Russian README](../README.ru.md)
provide a one-command example backed by the complete
[`examples/quickstart.json` brief](../examples/quickstart.json).
On the audit Mac, `/usr/bin/python3` reports 3.9.6 and Python 3.11.18 is available
separately as `python3.11`. Checking the actual interpreter version and identifying
the new-file and existing-parent requirements resolves the observed setup
friction. The generator reports path or brief errors and checks the package
before publication. A second setup tool would duplicate those checks.

The centered header, technology badges, visual proof and engineering sections
follow the owner's current portfolio documentation. The four showcase examples
and KMDStudio identity remain in place.
[FirstDeal](https://github.com/apollogens/FirstDeal/blob/main/README.md) ·
[OOP Design Project](https://github.com/apollogens/OOP-Design-Project/blob/main/README.md)

Local Word 16.115.3 opened the quick-start DOCX read-only and rendered one A4
page. The DOCX SHA-256 is
`e140c2533d85b32a319f649e674bb1ca355ce710b4d879e44bb8b5367298e6c7`.
The local release evidence uses the retained, genuine showcase previews and
receipts for the richer designs. [Showcase](../artifacts/showcase)

## Evaluation

Standalone qualification is **BLOCKED** pending an independently authorized
shell-enabled Codex host. Both matched tracks and the owner holdout are
**NOT RUN**. The installed CLI supports the necessary options. The prior nested
host did not produce evidence of shell execution. The IV pilot defines mandatory
checks and visual anchors and adds a natural request with an editorial reading
sequence. [Pilot procedure](../evals/README.md#document-excellence-iv-pilot)

## Architecture and verification review

| Problem | Evidence | Alternatives | Selected solution | Regression coverage |
| --- | --- | --- | --- | --- |
| An action list follows the evidence table too closely on the fourth page of the portable Cooler Route report. | Retained Word output ends the table rule three blank pixel rows above the first bullet. The layout already supplies spacing for some prose transitions. | Use a separate heading or paragraph, raise list spacing globally, or expose the existing component gap on the affected list. | Optional `list.space_before` in creative and hybrid briefs. The first native list paragraph gets the KDL component gap. The generator and verifier keep separate responsibilities. | Schema and semantic checks, editable text and package comparisons, and verifier rejection of missing or misplaced spacing. A matched Word render leaves pages 1–3 identical and increases the gap to 27 blank rows. [Full page and reproduction](../artifacts/document-excellence-iv) |
| The portable runner could accept incomplete host evidence or suggest activation from an artifact. | Lifecycle and exact-copy edge cases, and command mentions in traces, can be tested locally without a provider call. | Rely on artifact presence, build a second evaluator, or harden the existing checks. | Require the byte-exact host proof and complete trace, record artifact evidence independently, and keep an explicit activation review. | Synthetic host trace, routing, failure retention and artifact tests. The live trial remains gated. [Pilot protocol](../evals/README.md#document-excellence-iv-pilot) |
| First-run instructions assume a compatible default interpreter and an appropriate output path. | The host's system Python is 3.9.6. Publishing requires an existing parent and a fresh path. | Add a setup helper or surface the actual prerequisites and run a minimal fixture. | One asset-free brief, explicit interpreter check, and targeted troubleshooting. | Normal CLI, independent DOCX package check and one-page Word render. |

`generate.py` already separates entry-point policy and publication from
`spec.py`, `layout.py`, `ooxml.py` and `review_docx.py`. Layout and verification
are the largest modules reviewed. Reusing the existing paragraph emission and
spacing verification meets the layout requirement with a bounded change.
Schema and runtime validation express different constraints, and the verifier
parses the actual package. Keeping generator and verifier separate preserves
independence. Profile tables, font declarations and fallback handling stay
within the design layer. The skill still routes specialized reading on demand.
No measured bottleneck or demonstrated defect justified wider refactoring.

The defensive review followed the existing trust boundaries for embedded
instructions, approved assets, path and publication checks, ZIP/XML bounds and
Office package relationships. The new list flag accepts a boolean and maps it
to a pre-existing, bounded numeric spacing token. It adds no part, relationship,
asset source or execution permission. Native decoder and renderer isolation and
host authorization remain operator responsibilities.
[Architecture](ARCHITECTURE.md) · [Threat model](threatmodel.md)

## Scoped performance

The existing phase benchmark ran 15 repeats per fixture and phase on macOS
26.6.1 ARM64 with CPython 3.11.18. Rows show baseline → candidate medians in
milliseconds. The fixtures omit the new spacing option and preserve their
package sizes.

| Fixture | Blocks | DOCX bytes | Parse and validate | Generate | Verify |
| --- | ---: | ---: | ---: | ---: | ---: |
| Reading room booking | 5 | 4,776 | 1.324 → 1.361 | 2.725 → 2.746 | 4.435 → 4.070 |
| Dispatch readiness | 8 | 5,265 | 1.685 → 1.725 | 4.927 → 5.204 | 8.119 → 8.637 |
| The Edge of the Water | 19 | 214,603 | 2.024 → 2.062 | 7.194 → 6.965 | 6.091 → 6.152 |

Fresh CLI help startup medians were 64.281 and 63.103 ms. Peak traced Python
allocations stayed within 278 bytes of baseline for these three fixtures.
These single-host timings do not establish a speedup. The benchmark excludes
process RSS and native Word allocations. Agent runtime, tokens, reference
usage and corrections remain unmeasured pending the matched trial.
[Benchmark tool](../tools/measure_docx.py) · [Prior methodology](PERFORMANCE-DOCUMENT-EXCELLENCE-III.md)

## Verification gates

| Gate | Result |
| --- | --- |
| Bilingual presentation and onboarding | **PASS.** GitHub's Markdown API rendered both READMEs. Chromium inspection used two viewport widths (1280 and 390 CSS pixels), light and dark Markdown styles, and rendered Mermaid diagrams. The local-link check covers both root documents and their language switch. The standard-library CLI generated the minimal brief, and Word 16.115.3 rendered it as one page. |
| Native visual correction | **PASS.** The same-source Word comparison improved the table-to-list spacing and retained four pages and editable content. |
| Clean bundle and frozen regressions | **PASS.** CPython 3.11.18 passed 82 local tests. A site-disabled portable extraction reproduced all eleven frozen outputs and the five showcase packages with retained receipt checks. The ZIP has 40 canonical skill files, 107,606 bytes and SHA-256 `900f988a4d3835e7874aa457aa83296b2fa32a972a30a59f4269214093999e1d`. |
| Quality and scoped defensive checks | **PASS** for local Ruff checks, installed dependency consistency, the OSV check for the installed verification packages and the tested package boundaries. The full independent security review remains **NOT RUN**. |
| Hosted CI | **PASS** for all five jobs on the baseline. Candidate job results are tracked against the head revision on [PR #2](https://github.com/apollogens/KMDStudio/pull/2/checks). |
| Standalone qualification and matched evaluation | Host **BLOCKED**. Both tracks and the owner holdout **NOT RUN**. |
| Fonts and recipient interoperability | **PARTIAL.** Word evidence covers the 21 qualified faces and one local fallback edition. Separate recipient open, edit, save and reopen is **NOT RUN**. |
| Human and accessibility acceptance | Owner visual acceptance **NOT RUN**. Accessibility **PARTIAL** with structural evidence. Assistive-technology testing remains incomplete. |
| Production PDF | **BLOCKED** pending renderer containment qualification. |
| Publication | **PARTIAL.** Development review uses PR #2. The redistribution license and stable release still require owner approval. |

Overall acceptance is **PARTIAL**. The baseline and candidate checks establish
reproducible outputs and scoped behavior. Autonomous design effectiveness remains
an open product hypothesis.

## References used

- [Agent Skills specification](https://agentskills.io/specification) and
  [Codex skill discovery](https://learn.chatgpt.com/docs/build-skills) informed
  the canonical entry point and the separate discovery check.
- [OpenAI skill evaluations](https://developers.openai.com/blog/eval-skills)
  and [evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices)
  informed the trace-driven runner and predefined task criteria.
- [GitHub diagrams](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams)
  informed the inline Mermaid architecture in both README files.
- The architecture accounts for the supported package and schema contracts.
  [Microsoft Open XML SDK](https://learn.microsoft.com/en-us/office/open-xml/open-xml-sdk) ·
  [Python 3.11 ZIP support](https://docs.python.org/3.11/library/zipfile.html) ·
  [JSON Schema 2020-12](https://json-schema.org/draft/2020-12)

## Owner release checklist

- [ ] Accept the Word designs after inspecting the full pages and the editable files.
- [ ] Authorize and qualify a standalone Codex host, then collect matched agent
  evidence and run the separately held owner task.
- [ ] Verify on a separate recipient machine, including substitution and reflow,
  open, edit, save and reopen, and assistive navigation.
- [ ] Complete the independent release security review and the production PDF
  containment qualification if production PDF is in scope.
- [ ] Approve the project redistribution license and review third-party terms.
- [ ] Approve the GitHub description and topics. Review the existing
  [social preview](../artifacts/brand/github-social.jpg) before setting it.
- [ ] Approve release notes and identify the target revision after the applicable gates pass.

### GitHub metadata proposal

**English.** AI-assisted document design engine and portable Agent Skill for
native, editable Word documents. Structured briefs, design systems,
deterministic OOXML generation, and automated verification.

**Russian.** Инструмент автоматизированного дизайна документов и переносимый
навык для ИИ-агентов. Структурированные брифы, дизайн-система, детерминированная
генерация редактируемых Word-документов и автоматическая проверка результата.

**Topics.** `agent-skills`, `ai-engineering`, `document-generation`, `python`,
`docx`, `ooxml`, `design-system`, `typography`, `automation`, `json-schema`,
`software-architecture`, `document-design`.
