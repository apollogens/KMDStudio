# KMDStudio project status

5 December 2026, Europe/Moscow

KMDStudio 0.7.0rc1 is a development candidate for structured, creative and hybrid editable A4 documents. Fifteen on-demand design decisions and five composition studies guide the host from a reader's task to native Word controls. Five authored documents demonstrate the workflow, including two editions of one source. The seven established structured briefs match both archived comparison versions byte for byte. [Candidate verification](VERIFICATION-v0.7.0rc1.md)

The v0.8 development branch adds dependency-free editable PPTX generation, ordered slides, native notes and independent package review. Four authored decks exercise the format, including a Cyrillic technical lesson, two treatments of the same exhibition source and an analytical decision brief. PowerPoint for Mac opened and exported all 32 slides. [Presentation verification](VERIFICATION-PRESENTATION.md)

Document Excellence II qualifies seven modern families in Word for macOS, adds native Word typographic roles and exact named weights, and compares two typography-only editions and four editorial designs. The open recipient, human review and matched small-model checks are recorded with the evidence. [Typography verification](VERIFICATION-DOCUMENT-EXCELLENCE-II.md) · [Editable gallery](../artifacts/document-excellence-ii)

Document Excellence III adds a Word-first product identity and four reproducible showcase documents. A separate model reviewer scored the original four editions and the fallback. The acceptance audit fixed the native column headings and two diagram-to-table transitions, with matching Word evidence. Human acceptance and autonomous design effectiveness remain open. A second six-page edition demonstrates the configured font fallbacks. The document contract supports a shared native bar maximum and a bounded opening-heading gap for continuous columns. The standalone model trial and recipient font embedding remain open. [Showcase](../artifacts/showcase) · [Verification](VERIFICATION-DOCUMENT-EXCELLENCE-III.md) · [Measurements](PERFORMANCE-DOCUMENT-EXCELLENCE-III.md)

Document Excellence IV adds synchronized English and Russian portfolio pages,
an asset-free CLI quick start, a stricter pilot protocol and opt-in list
spacing reproduced in Word on a frozen report. Standalone qualification is
blocked and model outcomes remain unmeasured.
[IV verification and release checklist](DOCUMENT_EXCELLENCE_IV.md)

Document Excellence V adds read-only DOCX design preflight, shorter entry-point routing and a focused correction workflow. A single native table width change resolved a two-page Word defect without changing source. Four frozen challenge briefs produced the same 19 pages under both milestones. The portable evaluation candidate, spec, acceptance gates and matched evidence are frozen. Live autonomous acceptance remains open. [V evidence](../specs/001-autonomous-design/evidence.md) · [Word comparison](../artifacts/document-excellence-v/README.md)

## Milestones

| Version | Delivered | Evidence |
| --- | --- | --- |
| 0.1.0 | Portable skill, bounded brief, editable Word and initial PDF verification. | [Verification](VERIFICATION-v0.1.0.md) |
| 0.2.0 | Six KDL profiles, semantic controls, native components and stronger gates. | [Verification](VERIFICATION.md) |
| 0.3.0rc1 | Reviewed raster import, host-generated imagery and Windows/Ubuntu CI. | [Verification](VERIFICATION-v0.3.0rc1.md) |
| 0.4.0rc1 | Native continuous columns, paired figures, illustrated covers and a same-source networking comparison. | [Verification](VERIFICATION-v0.4.0rc1.md) |
| 0.5.0rc1 | Mode selection, editable editorial composition and five benchmark DOCX files with anonymous previews. | [Acceptance plan](PLAN-v0.5.0.md) · [Verification](VERIFICATION-v0.5.0rc1.md) |
| 0.6.0rc1 | Bounded quality records, observed typography, report and lesson refinements, native data bars and anonymous before-and-after evidence. | [Acceptance plan](PLAN-v0.6.0.md) · [Verification](VERIFICATION-v0.6.0rc1.md) |
| 0.7.0rc1 | Selective design knowledge, contrasted report concepts, six-page exhibition guide, native technical lesson, quiet booking and an explicit modern Word mode. | [Acceptance plan](PLAN-v0.7.0.md) · [Verification](VERIFICATION-v0.7.0rc1.md) |

## Global capability matrix

Statuses apply to the observed candidate scope. PASS records a verified path. PARTIAL marks a demonstrated path with open scope.

| Capability | Current | Evidence and scope |
| --- | --- | --- |
| ACT-01 Skill activation | NOT RUN | Explicit local CLI works from a fresh skill extraction. Controlled model-based activation still awaits a shell-enabled host. |
| CNT-01 Source analysis | PARTIAL | Frozen content, required IDs and exact text are verified after authorship. Autonomous extraction is unmeasured. |
| DIR-01 Art direction | PARTIAL | Fifteen cards inform the five authored outputs and two same-source report concepts. Independent preference and autonomous choices remain unmeasured. |
| REF-01 Reference interpretation | PASS | Host-authored choices derived from the supplied imagery appear in new synthetic documents. Autonomous interpretation of unseen imagery is unmeasured. |
| TYP-01 Typography | PASS | A fresh Word 16.115.2 session reproduced all 21 qualified faces. A fallback edition was proofed on the same host. Recipient editing remains open. [Type Library](TYPE-LIBRARY.md) |
| CLR-01 Color system | PASS | Semantic foreground contrasts, warm or dark panels and legible captions in the inspected examples. Print and background rendering depend on the viewer. |
| LAY-01 Composition | PASS | Existing native components express a dense evidence page, art-led opening, varied exhibition sequence and quiet asymmetric booking. Word and Writer agree on the five historical page counts. A matched Word rendering verifies opt-in list spacing. |
| CMP-01 Native components | PASS | Twelve block types share one generator. Existing editable components retain their output. |
| ART-01 Image generation workflow | PASS | Three original illustrations prepared via authorized host-native ImageGen. Native exact data, code and diagrams stay separate from generated art. |
| ART-02 Raster import | PASS | Existing asset hashes, bounds and normalized PNG verification remain in effect. Native decoder containment is a host responsibility. |
| ICO-01 Packaged icons | PASS | The two existing verified derivatives and notices are retained. |
| DIA-01 Technical diagrams and information graphics | PARTIAL | Editable ordered steps and zero-based table bars work. Two matched report tables show a shared domain with exact values. More complex graph structures remain open. |
| DOC-01 Editable DOCX | PASS | The clean-package CLI reproduces all nine new stages. Open XML SDK accepts each. Word repaginates the five final editable documents. |
| PDF-01 Qualified PDF delivery | BLOCKED | Static validator tests pass. Production export requires a qualified host for the renderer and descendants. |
| PPT-01 PPTX | PASS | Editable fixed-canvas output uses native titles, blocks, diagrams, pictures, tables and notes. Standalone review verifies the package and editable brief content. PowerPoint for Mac opened the four benchmark decks without repair. |
| TXT-01 Fidelity | PASS | Both report concepts preserve source reading order, descriptions and image bytes. The Russian lesson preserves the exact editable listing and verified results. |
| SEC-01 Output checks | PASS | Existing path, ZIP, XML, field, relationship, image and section checks pass. The optional settings part accepts one fixed compatibility entry and is independently checked. Independent release security review remains open. |
| VIS-01 Visual verification | PARTIAL | The four original showcases met the independent model review rubric. The audit corrected four pages across both Doorway editions, Contour and Dispatch. Owner and recipient acceptance remain open. [Showcase review](VERIFICATION-DOCUMENT-EXCELLENCE-III.md) |
| QA-01 Correction traceability | PASS | Three new bounded correction records retain the initial and final versions, locations and native fidelity. The four earlier records still pass. |
| ACC-01 Accessibility | PARTIAL | Word Accessibility Assistant completed the mode 15 lesson check and reported no issues. PPTX validates title placeholders, asset descriptions, and table headers structurally. PowerPoint Checker and screen-reader testing remain open. |
| QA-02 Read-only DOCX preflight | PASS | Canonical validity, effective geometry, likely wraps, and renderer questions are reported before generation. [Word evidence](../artifacts/document-excellence-v/README.md) |
| EVA-01 Agent evaluation | NOT RUN | The V natural pilot uses ordinary, IV and V, with frozen II optional. The explicit pilot uses IV and V. Host qualification remains blocked. [Pilot](../evals/README.md#document-excellence-v-pilot) |
| PLT-01 Platform compatibility | PARTIAL | Word and Writer examined on Windows. PowerPoint 16.115.2 and CPython 3.11.18 verified on Apple Silicon. The workflow includes a native macOS core job and preserves the Windows and Ubuntu matrix. |
| PKG-01 Portable skill | PASS | Fresh extraction under site-disabled Python reproduces Word and PowerPoint benchmarks. |
| CI-01 Hosted verification | TRACKED | Four preserved Windows and Ubuntu matrix jobs and a macOS ARM64 core job exercise clean packaging and benchmark reproduction. See [PR checks](https://github.com/apollogens/KMDStudio/pull/2/checks). |
| PUB-01 Distribution | PARTIAL | [PR #2](https://github.com/apollogens/KMDStudio/pull/2) is the development review surface. Owner license approval and stable release remain open. |

Existing lock files, raster bounds, source illustrations, benchmarks and evaluation gates were reused. Independent owner acceptance, assistive-technology testing, qualified production PDF and a stable release remain open. See the [architecture](ARCHITECTURE.md), [security policy](../SECURITY.md) and [roadmap](ROADMAP.md).
