<div align="center">

[Русский](README.ru.md)

# KMDStudio

### Design intelligence for editable documents

**Python · Agent Skills · OOXML · JSON Schema · Design Systems**

*Designed to be edited.*

[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-252341?logo=python&logoColor=D9EC95)](pyproject.toml)
[![Agent Skill](https://img.shields.io/badge/Agent_Skill-KMDStudio-D9EC95?labelColor=252341)](skills/kmdstudio/SKILL.md)
[![GitHub Actions — Verify skill](https://github.com/apollogens/KMDStudio/actions/workflows/verify.yml/badge.svg?branch=dev%2Fvisual-intelligence&event=push)](https://github.com/apollogens/KMDStudio/actions/workflows/verify.yml?query=branch%3Adev%2Fvisual-intelligence)

[Showcase](#showcase) · [My contribution](#my-contribution) · [Engineering](#engineering) · [Architecture](#architecture) · [Quick start](#quick-start) · [Verification](#verification)

</div>

[![KMDStudio in ink and lime with two pages rendered in Word, an illustrated doorway cover and an annotated contour-reading lesson.](artifacts/brand/readme-hero.jpg)](#showcase)

KMDStudio is an AI-assisted document design and generation system built around a portable Agent Skill and a deterministic Python engine. It explores how AI can support editorial design, typography, visual hierarchy, and document composition while preserving native Office content and reproducible generation.

The host agent analyzes the source material, chooses the art direction, and records the content and layout in a structured brief. The engine builds the Office file, and a separate verifier checks the generated package against the supported contract. Word is the primary delivery format. Editable PowerPoint generation has a separate [verification record](docs/VERIFICATION-PRESENTATION.md).

## Showcase

Four authored documents produced from frozen synthetic source material. The previews preserve full page proportions and use genuine Microsoft Word for Mac 16.115.3 renders. Open the full-page PNGs to read the documents at 953 × 1348 pixels. [Reproduction and retained evidence](artifacts/showcase/README.md)

### A Doorway in the Rain

[![Two full pages from an editorial field guide, with an illustrated cover and a diagram of a doorway in use.](artifacts/brand/a-doorway-in-the-rain.jpg)](artifacts/showcase/a-doorway-in-the-rain-pages)

A six-page field guide to observing how rain changes a public entrance.

[Editable DOCX](artifacts/showcase/a-doorway-in-the-rain.docx) · [Full pages](artifacts/showcase/a-doorway-in-the-rain-pages) · [Source](examples/showcase/a-doorway-in-the-rain.source.md) · [Brief](examples/showcase/a-doorway-in-the-rain.json) · [Word receipt](artifacts/showcase/a-doorway-in-the-rain-word.json)

### Читаем рельеф

[![Two full pages from a Russian cartography lesson, with an illustrated cover and an annotated elevation profile.](artifacts/brand/contour-reading.jpg)](artifacts/showcase/contour-reading-pages)

A six-page Russian lesson in reading contour maps and plotting an elevation profile.

[Editable DOCX](artifacts/showcase/contour-reading.docx) · [Full pages](artifacts/showcase/contour-reading-pages) · [Source](examples/showcase/contour-reading.source.md) · [Brief](examples/showcase/contour-reading.json) · [Word receipt](artifacts/showcase/contour-reading-word.json)

<details>
<summary><strong>Dispatch handoffs and Saturday Repair Table</strong></summary>

### Dispatch handoffs

[![Two full pages from a dispatch report showing a late-shift metric and a comparison table with proportional bars.](artifacts/brand/last-mile-handoff.jpg)](artifacts/showcase/last-mile-handoff-pages)

A four-page report comparing on-time handoff rates on a shared scale.

[Editable DOCX](artifacts/showcase/last-mile-handoff.docx) · [Full pages](artifacts/showcase/last-mile-handoff-pages) · [Source](examples/showcase/last-mile-handoff.source.md) · [Brief](examples/showcase/last-mile-handoff.json) · [Word receipt](artifacts/showcase/last-mile-handoff-word.json)

### Saturday Repair Table

[![Two full pages from a community repair pilot proposal, with an itemized budget and an operating record.](artifacts/brand/saturday-repair-table.jpg)](artifacts/showcase/saturday-repair-table-pages)

A two-page proposal for deciding whether to approve a community repair pilot.

[Editable DOCX](artifacts/showcase/saturday-repair-table.docx) · [Full pages](artifacts/showcase/saturday-repair-table-pages) · [Source](examples/showcase/saturday-repair-table.source.md) · [Brief](examples/showcase/saturday-repair-table.json) · [Word receipt](artifacts/showcase/saturday-repair-table-word.json)

</details>

<details>
<summary><strong>Doorway fallback edition and earlier benchmarks</strong></summary>

The six-page fallback edition uses the same source and brief with the engine's configured fallback faces. [Editable DOCX](artifacts/showcase/a-doorway-in-the-rain-portable.docx) · [Full pages](artifacts/showcase/a-doorway-in-the-rain-portable-pages) · [Source](examples/showcase/a-doorway-in-the-rain.source.md) · [Brief](examples/showcase/a-doorway-in-the-rain.json) · [Word receipt](artifacts/showcase/a-doorway-in-the-rain-portable-word.json)

[Document Excellence II](artifacts/document-excellence-ii/README.md) · [Document Excellence I](artifacts/document-excellence/README.md) · [Earlier review artifacts](artifacts/v0.7.0rc1/review/README.md) · [Benchmark briefs](examples/benchmarks/README.md)

</details>

## My contribution

I initiated the project, defined its concept and requirements, established its document-first direction, and guided architectural and visual decisions.

My work includes planning development iterations, defining design and engineering constraints, selecting visual references, coordinating AI-assisted implementation, reviewing generated documents, and assessing technical results against acceptance criteria.

AI coding agents assist with implementation, research, testing, documentation, and code review. I guide development and retain responsibility for product direction and owner acceptance.

## Engineering

### Spec-driven development

For bounded product changes, the project fixes requirements and acceptance criteria before implementation, checks task coverage, then verifies each requirement against regressions, Word pages or trial evidence. The repository adapts GitHub Spec Kit’s methodology using Markdown and its existing test tools. [Project constitution](specs/constitution.md) · [V specification](specs/001-autonomous-design/spec.md) · [Traceability](specs/001-autonomous-design/evidence.md)

### Document generation and OOXML

The standard-library Python core builds WordprocessingML and serializes it into a deterministic `.docx` package. Brief blocks map to native Word headings, paragraphs, lists, tables, and code listings. Code keeps exact text, including indentation. Tables remain editable, and raster figures carry editable captions and alternate descriptions. [Word authoring workflow](skills/kmdstudio/references/workflow.md)

### AI workflow and design intelligence

The portable skill starts by identifying what the reader will decide, learn, or do. Structured mode starts from a design profile, creative mode supports a document-specific concept, and hybrid mode combines the two. The agent opens decision cards and composition studies as needed, then records its choices in the JSON brief. The generator executes those choices deterministically for the same brief, approved assets, and font declarations. [Agent Skill](skills/kmdstudio/SKILL.md) · [Design decisions](skills/kmdstudio/references/design.md) · [Creative direction](skills/kmdstudio/references/creative.md)

### Design system and typography

KDL provides six profiles and semantic tokens for typographic roles, color, spacing, and density. Briefs can adjust composition with continuous columns, paired figures, and scoped overrides. Operators declare optional faces only after checking the rendering environment. The generator applies configured fallbacks when declarations are absent. A retained Word edition shows the result on the documented host. [Type library](docs/TYPE-LIBRARY.md) · [Composition](skills/kmdstudio/references/composition.md)

### Validation and security

JSON Schema documents the bounded brief. A standard-library validator enforces the supported structural subset and cross-field rules. The brief references assets by ID. The operator supplies a reviewed illustration manifest and its digest, and the engine checks the asset bytes before packaging. A separate verifier reads the serialized package and checks ZIP parts, XML, relationships, and supported content fidelity. The CLI publishes a new file in the approved workspace only after verification and rejects overwrites. Regression tests exercise these boundaries. Optional read-only DOCX preflight uses the same validated inputs to report narrow table columns, potential table and code wrapping, and font uncertainty before writing a file. [Document schema](skills/kmdstudio/schemas/document.schema.json) · [Security policy](SECURITY.md) · [Threat model](docs/threatmodel.md)

### Testing and engineering quality

The project uses `unittest`, frozen DOCX and PPTX digests, Ruff, and clean-bundle regeneration. GitHub Actions covers Windows and Ubuntu, with a separate macOS ARM64 core job. Automated checks compare retained Word render hashes to receipts. Visual inspection uses Word, while model evaluation and human acceptance have their own acceptance gates. Scoped benchmarks measure Python phases and warm Word diagnostics on the recorded host. [Verification](#verification) · [Performance measurements](docs/PERFORMANCE-DOCUMENT-EXCELLENCE-III.md)

## Technology stack

| Layer | Technology and role |
| --- | --- |
| Runtime | Python 3.11+ standard library for the offline, dependency-free document core. |
| Host integration | [Agent Skills specification](https://agentskills.io/specification) for portable instructions, scripts, references, and assets. |
| Brief contract | UTF-8 JSON, JSON Schema and the standard-library runtime validator. |
| Package and content | OOXML, OPC and XML. Native WordprocessingML and DrawingML keep supported content editable in Office. |
| Design system | KDL profiles and semantic design tokens resolve typography, color, density, and spacing. |
| Optional tooling | Hash-pinned [Pillow](skills/kmdstudio/requirements-raster.lock) for raster import and [pypdf](skills/kmdstudio/requirements-pdf.lock) for PDF validation. LibreOffice is an external renderer in the optional PDF workflow. Production PDF remains blocked pending containment qualification. |
| Development and CI | `unittest`, Ruff, a [hash-pinned CI lock](requirements/ci.lock), and [GitHub Actions](.github/workflows/verify.yml). |
| External visual verification | Microsoft Word for page, font and layout diagnostics. The DOCX core runs with Python alone. |

## Architecture

The host agent plans the document. The checked-in scripts then validate the brief and its approved asset IDs, resolve KDL, serialize native content, and verify the resulting package before publishing it locally. The agent revises the brief when validation or page review calls for a correction.

```mermaid
flowchart TD
    accTitle: KMDStudio document workflow
    accDescr: The host builds a brief from source material. Validation checks the brief and approved assets. Package verification precedes delivery. Visual review can send corrections back to the host.
    source["Request and<br/>source material"] --> host["Host agent"]
    host --> design["Design knowledge<br/>and art direction"]
    design --> brief["Structured<br/>JSON brief"]
    brief --> validate["Schema and<br/>semantic checks"]
    assets["Approved<br/>assets"] --> validate
    validate --> kdl["KDL token<br/>resolution"]
    kdl --> build["Native OOXML<br/>construction"]
    build --> verify["Independent<br/>package check"]
    verify --> doc["Editable DOCX"]
    doc --> render["Optional render<br/>and review"]
    render -.-> host
```

[Architecture and module boundaries](docs/ARCHITECTURE.md)

```text
skills/kmdstudio/
├── SKILL.md      Agent entry point
├── agents/       Host metadata
├── references/   Design and workflow guidance
├── schemas/      JSON contracts
├── scripts/      Generator, layout, validation, and verification
└── assets/       Packaged assets and licenses
examples/         Briefs and frozen source material
artifacts/        Editable deliverables, renders, and regression evidence
evals/            Agent pilot runner, cases, and judging
tools/            Bundle, measurement, and Office diagnostics
tests/            Unit and regression tests
docs/             Architecture, security model, and verification records
requirements/     Development and CI dependency locks
.github/workflows/ GitHub Actions
```

## Quick start

Use a local checkout, Python 3.11 or newer, and a writable local filesystem that supports hard links. Check the interpreter with `python3 --version` or `python --version` on Windows. The [complete minimal brief](examples/quickstart.json) uses the default workflow and requires no optional assets or fonts.

If you need a checkout of the development preview:

```sh
git clone --branch dev/visual-intelligence https://github.com/apollogens/KMDStudio.git
cd KMDStudio
```

### Generate a Word document

From the repository root on macOS or Linux:

```sh
python3 -E -s -B skills/kmdstudio/scripts/generate.py \
  --root "$PWD" --spec examples/quickstart.json --output artifacts/quickstart-local.docx
```

On Windows PowerShell:

```powershell
python -E -s -B skills/kmdstudio/scripts/generate.py --root (Get-Location).Path --spec examples/quickstart.json --output artifacts/quickstart-local.docx
```

The expected result is `artifacts/quickstart-local.docx`. The CLI prints `PASS` after package and editable-content verification. Open the file in Word to review its layout and edit its contents. Use a fresh output filename on each run.

### Use the skill in Codex

Open a Codex session with access to the project folder and local Python. Ask it to read the canonical [SKILL.md](skills/kmdstudio/SKILL.md) explicitly by path. This entry point needs no skill installation. For installation-based discovery and `$kmdstudio` invocation, see the [Codex skill documentation](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills).

**English example**

> Read `skills/kmdstudio/SKILL.md`. Use `examples/showcase/last-mile-handoff.source.md` to design an editable Word brief for a dispatch manager. Put the decision before the evidence, preserve the denominators and use one comparison scale. Save the verified result to `artifacts/dispatch-brief-local.docx`.

**Russian example**

> Прочитай `skills/kmdstudio/SKILL.md`. На основе `examples/showcase/contour-reading.source.md` подготовь редактируемое занятие в Word по чтению горизонталей. Сохрани исходные числа, выдели порядок действий и оставь место для практики. Проверь файл и сохрани его в `artifacts/contour-lesson-local.docx`.

### Troubleshooting

| Symptom | What to check |
| --- | --- |
| Python is older than 3.11 | Select a supported interpreter, for example `python3.11` on macOS or `py -3.11` on Windows, and repeat the command. |
| The output path is blocked | Set `--root` to the absolute checkout path and use a relative `.docx` path under an existing directory. Choose a new filename and use a local filesystem with hard-link support. |
| The brief, asset, or manifest is rejected | Read the CLI's `BLOCKED` message and check required fields, unique IDs, and input bounds. For custom illustrations, use the reviewed manifest and its matching SHA-256 digest together. [Workflow and field reference](skills/kmdstudio/references/workflow.md) |
| The target app substitutes fonts or repaginates | Prepare the exact licensed faces if needed, restart Word after font activation, verify the effective faces, then declare them with `--available-font`. You can also omit optional declarations and review the fallback edition in the target application. [Font setup and proofing](docs/TYPE-LIBRARY.md#reproduce-on-macos) |

## Verification

Run the standard-library tests and the clean-bundle check from a complete checkout. On Windows, replace `python3` with `python`.

```sh
python3 -E -s -B -m unittest discover -s tests -v
python3 -E -s -S -B tools/verify_bundle.py --presentation-artifacts artifacts/presentation
```

The bundle check exercises generation from an isolated skill extraction, compares eleven frozen DOCX/PPTX regressions, and checks the five retained showcase editions and their Word receipts. Document Excellence V passed 90 local tests and the clean-bundle check, including all eleven frozen regressions. The independently audited baseline `042c814` passed 78 local tests and five hosted jobs. [V evidence](specs/001-autonomous-design/evidence.md) · [Document Excellence IV](docs/DOCUMENT_EXCELLENCE_IV.md) · [Prior verification](docs/VERIFICATION-DOCUMENT-EXCELLENCE-III.md) · [Baseline CI run](https://github.com/apollogens/KMDStudio/actions/runs/46777801974)

| Gate | Recorded scope |
| --- | --- |
| Automated structure and editability | Package, supported content and security regressions have passing evidence. Independent release-wide security review remains open. |
| Local visual and font review | Word rendering retained for four showcase documents and a fallback edition. Seven families and 21 static faces qualified on the documented Word host. Recipient-machine open, edit, save and reopen testing remains **NOT RUN**. |
| Model-based review | A separate model reviewed the authored showcase. The standalone shell-enabled host is **BLOCKED** pending qualification. Matched autonomous model trials remain **NOT RUN**. |
| Human and accessibility review | Human design acceptance is **NOT RUN**. Supported accessibility structure has been checked. Assistive-technology testing remains incomplete. |
| Production PDF | **BLOCKED** pending renderer containment qualification. |

[Project status and capability matrix](docs/PROJECT_STATUS.md) · [Agent evaluation](evals/README.md#document-excellence-iv-pilot) · [Roadmap](docs/ROADMAP.md)

## License and distribution

KMDStudio is a publicly visible development preview. The package version is `0.7.0rc1`. Document Excellence V is a development milestone. The owner has yet to select a redistribution license for the project. Third-party components and assets follow their own terms. [Third-party notices](THIRD_PARTY_NOTICES.md) · [Owner release checklist](docs/DOCUMENT_EXCELLENCE_IV.md)
