# v0.8 presentation branch verification

28 November 2026, Europe/Moscow. Development baseline `05a8217b73712f90533356b67d767825d51d5a4c`. The native editable document and presentation paths passed locally. PowerPoint for Mac 16.115.2 opened four final packages without repair and exported all 32 slides for diagnostic inspection. The candidate remains in development pending owner acceptance, additional application and accessibility checks, and qualified PDF delivery.

## Verification matrix

| Check | Result | Evidence |
| --- | --- | --- |
| Local baseline | PASS | Apple Silicon ARM64 and project-local CPython 3.11.18. All 56 baseline tests passed. The existing README and local migration files were kept separate from the milestone changes. |
| Normal CLI and standalone review | PASS | The four final packages pass bounded ZIP, exact part and relationship checks, shape order, source text, geometry, notes, crop, alt text and approved image byte verification. Bounded source and native text record limits are enforced before publication. |
| Clean skill and Word regression | PASS | Fresh extraction runs the normal CLI under `python -E -s -S -B`. Word and PowerPoint do not require optional packages. Seven original structured DOCX fixtures are byte-identical to the 0.7.0rc1 archive on the same interpreter, with older pinned comparisons retained. The existing creative, hybrid and quality records remain in the bundle test. |
| Test and dependency checks | PASS | 60 tests with optional validators, including simple package mutations, archive and image integrity, source fidelity and no-overwrite cases. Site-disabled Python runs 55 and skips five pre-existing optional PDF/raster cases. Ruff, pip check and existing OSV audit passed. No new runtime or development dependency was added. |
| Format conformance | PASS / NOT RUN | The corrected package profile's PresentationML and DrawingML parts passed independent ECMA-376 Transitional XSD checks on all four decks. Microsoft Open XML SDK was unavailable on this Mac. Macintosh application opening and edit evidence are recorded separately. |
| PowerPoint application | PASS | PowerPoint for Mac 16.115.2 opened all four final decks under their original names and produced eight diagnostic pages per deck. Native title and URL edits, saved notes, table cell changes and a bar resize were verified in separate Office-saved copies. |
| Accessibility | PARTIAL | Titles are native placeholders. Object order, approved alt text, table headers and relevant KDL text contrasts are structurally checked. Application Accessibility Checker, assistive technology, keyboard traversal and dynamic read order were not exercised. |
| Full visual review | PASS for inspected Mac output | All 32 slides inspected at 1280 × 720 and in contact sheets. No blocking fit, crop, overlap or readability defect was found. Independent critique identified arrowhead scale, narrow editorial measure and table spacing opportunities. Human design acceptance remains NOT RUN. |
| Product skill discovery | PASS | Local Codex app-server `skills/list` returned the candidate in a separate acceptance workspace. The workspace contains standalone synthetic source and prompts for explicit, implicit and negative activation. |
| Autonomous activation and paired agent evaluation | NOT RUN | Earlier nested evaluations were left unchanged. Skill discovery and authored artifacts are distinct from autonomous completion. No model-turn duration or token comparison is reported. |
| Production PDF | BLOCKED | Office exports were visual diagnostics. Verified renderer process and descendant containment remains required for production. |
| Hosted CI | See commit checks | The existing Windows and Ubuntu jobs remain. The `macos-15` job checks the actual ARM64 architecture and dependency-free core. [Draft PR checks](https://github.com/apollogens/KMDStudio/pull/1/checks) |

## Correction evidence

1. The initial PowerPoint proof with notes prompted for recovery. The notes master shared a physical theme with the slide master. A distinct fixed notes theme and explicit presentation properties were added to align with the format and application behavior. Both parts have independent package checks. Final decks opened without repair. [PresentationML part requirements](https://learn.microsoft.com/en-us/office/open-xml/presentation/structure-of-a-presentationml-document) · [PowerPoint shared-theme investigation](https://github.com/gitbrent/PptxGenJS/issues/1443)
2. Initial Quick Look slide probes exposed ambiguous DNS return direction and uneven technical title wraps. The final technical sequence gives a clear return path and more room to wrapped text. Courier New replaced the default Consolas declaration for portable code output. PowerPoint exports contain actual Arial, Georgia and Courier New faces as appropriate. Cyrillic, slash, punctuation and numeric glyphs are visible in the technical deck.
3. The first PowerPoint render showed table copy close to the cell edges. Explicit native horizontal padding and vertical alignment improved the index and decision tables while preserving data and editable structure. The final affected slides were exported again. Gallery and study comparison images retain the named visual features. A longer narrow gallery line wraps awkwardly, the study cover caption is small in thumbnails, and the forward and return arrowheads differ in weight at projected size.

The existing Word cover's native style defines white `FFFFFF` text over navy `16364C` paragraph shading. Quick Look preserved the white text and omitted the shading and left rule in its HTML translation. Prior Writer evidence renders the same foreground and fill pair. The structured Word output remains byte-identical. The operator can select the existing `rule` cover in preview-specific work. LibreOffice was not installed or mounted during this milestone. Review of the earlier isolated-profile diagnostics confirmed both attempts exited without output. The same setup was not retried. [Previous Word verification](VERIFICATION.md) · [LibreOffice command-line documentation](https://help.libreoffice.org/latest/en-US/text/shared/guide/start_parameters.html)

## Sources, artwork and scope

The development atlas adds eight referenced studies or guidelines. No third-party design files were acquired or embedded. The two exhibition decks share the same three project-authored, already approved normalized PNGs and exact descriptions. Their respective ordered native content matches across variants. The native refill chart shares a zero baseline, preserves 4.0 and 1.6 kg per 100 completed uses, and verifies the 420:168 shape width ratio from actual XML. Native chart objects and embedded workbooks are outside this candidate. [Research atlas](DESIGN-RESEARCH-v0.7.0.md) · [Source and acceptance](../examples/benchmarks/presentations/source.md) · [Approved manifest](../examples/benchmarks/design-knowledge/assets/manifest.json)

Written and validation outputs retain no reviewer identification. Published binaries contain only synthetic source or approved original art. Application-authored edited copies and diagnostic PDFs remain local. The validator applies to freshly generated output. PowerPoint may change the package profile on save.

## Reproduce

```sh
.venv/bin/python -E -s -B -m unittest discover -s tests -v
.venv/bin/ruff check skills tests tools evals
.venv/bin/python -m pip check
.venv/bin/python -E -s -B tools/audit_dependencies.py
.venv/bin/python -E -s -S -B tools/verify_bundle.py \
  --presentation-artifacts artifacts/presentation
```

The [benchmark instructions](../examples/benchmarks/presentations/README.md) reproduce individual decks. Open each on an authorized host and export every slide for diagnostic visual review. Inspect the PowerPoint-rendered [native files and sheets](../artifacts/presentation), the [backend decision](PRESENTATION-BACKEND.md) and the [remaining roadmap](ROADMAP.md).
