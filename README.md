<div align="center">

# KMDStudio

**Design intelligence for editable documents.**

An Agent Skill that turns a natural-language request into a structured design brief, then into a real, editable Word document.

`Natural language → JSON brief → Native Office file → Verified output`

[Explore the gallery](#document-gallery) · [How it works](#how-it-works) · [Quick start](#quick-start) · [Project status](docs/PROJECT_STATUS.md)

**Python 3.11+ · Dependency-free generation · Windows / Linux / macOS ARM64 · Development preview**

</div>

> KMDStudio is a document-first project in active development. Professional visual quality is the goal, not a claim of completed artistic acceptance. Native PowerPoint generation is available as a secondary capability; further presentation expansion is paused while we refine Word design.

## Why KMDStudio?

Most AI-generated documents are either plain text with a little formatting or flattened graphics that are difficult to edit. KMDStudio separates **content and art direction from file construction**. The host agent plans the reader's experience; a deterministic Python engine builds native Office objects from a bounded JSON brief.

The result is a reproducible, editable document workflow: change the brief, regenerate a new file, inspect it, and refine the design without rebuilding everything by hand.

- **Structured:** predictable technical documents, guides, lectures, tables and code.
- **Creative:** original editorial direction, expressive typography, image-led covers and asymmetric compositions.
- **Hybrid:** combine editorial design with precise, editable technical and analytical content.

The six KMDStudio Design Language (KDL) profiles are starting points, not mandatory templates. Fifteen design decision cards, five composition studies and contrasting examples guide the host toward an appropriate visual concept.

## Document gallery

Actual rendered benchmark pages from the development history — not conceptual mockups. All accompanying DOCX files contain native editable content.

| Editorial report | Educational hybrid |
| :---: | :---: |
| <img src="artifacts/v0.7.0rc1/review/report-concepts.png" width="430" alt="Two report concepts with different typography and layout"> | <img src="artifacts/v0.7.0rc1/review/lesson.png" width="430" alt="Russian Python lesson with editable code and tables"> |
| [Evidence-led DOCX](artifacts/v0.7.0rc1/cooler-route-evidence.docx) · [Image-led DOCX](artifacts/v0.7.0rc1/cooler-route-place.docx) | [Download lesson DOCX](artifacts/v0.7.0rc1/rolling-window.docx) |

| Creative publication | Quiet professional document |
| :---: | :---: |
| <img src="artifacts/v0.7.0rc1/review/publication.png" width="430" alt="Six-page exhibition guide with original artwork"> | <img src="artifacts/v0.7.0rc1/review/booking.png" width="430" alt="Minimal booking confirmation with aligned amounts"> |
| [Download exhibition DOCX](artifacts/v0.7.0rc1/edge-of-the-water.docx) | [Download booking DOCX](artifacts/v0.7.0rc1/reading-room-booking.docx) |

[More examples and sources](examples/benchmarks) · [Before-and-after quality records](examples/benchmarks/quality) · [Design knowledge](docs/DESIGN-RESEARCH-v0.7.0.md)

The [Document Excellence I gallery](artifacts/document-excellence) contains four same-source comparisons reviewed in Word for macOS. Each includes an editable DOCX, full-page renders and an anonymous review sheet. The [benchmark briefs](examples/benchmarks/document-excellence) show native image framing, image-first pairs and shorter reading measures.

The [Document Excellence II gallery](artifacts/document-excellence-ii) shows seven verified font families in Word and six same-source comparisons. Open the editable report or lecture to inspect the decision hierarchy and writing space. [Type Library](docs/TYPE-LIBRARY.md) · [Visual review](docs/REVIEW-EDITORIAL-BLIND.md)

| Analytical report opening | Russian Python practice page |
| :---: | :---: |
| <img src="artifacts/document-excellence-ii/integrated/cooler-route-pages/page-01.png" width="330" alt="The report emphasizes 18 candidate sites and gives 240 observations a smaller supporting role"> | <img src="artifacts/document-excellence-ii/integrated/python-classes-pages/page-05.png" width="330" alt="The Python practice page includes four editable writing lines"> |
| [Editable report](artifacts/document-excellence-ii/integrated/cooler-route.docx) · [Aptos and Georgia edition](artifacts/document-excellence-ii/portable/cooler-route.docx) | [Editable lesson](artifacts/document-excellence-ii/integrated/python-classes.docx) |

## How it works

```mermaid
flowchart TD
    A["User request and authorized source material"] --> B["Host agent: content analysis and art direction"]
    B --> C["Versioned JSON design brief"]
    C --> D["Schema, resource and semantic checks"]
    D --> E["KDL and native Office generator"]
    E --> F["Independent package and content verification"]
    F --> G["Editable DOCX or PPTX"]
    G --> H["Authorized rendering and visual review"]
    H -->|"Revision needed"| C
    H -->|"Accepted within verified scope"| I["Deliver artifact and report limitations"]
```

**The model makes design decisions; the engine makes the file.**

JSON is the contract between the two. It records language, audience, purpose, design mode, semantic tokens, ordered content blocks, approved asset references and acceptance criteria. The generator validates the brief and constructs native OOXML using Python's standard library. Separate checks inspect the resulting package, content and supported security constraints.

For example, the following is a compact **design object excerpt**, not a complete document:

```json
{
  "profile": "technical-modern",
  "density": "balanced",
  "tokens": {
    "typography": { "code_pt": 11 },
    "spacing": { "margin_mm": 23 }
  },
  "footer": "Python workshop"
}
```

A complete brief also defines the content and acceptance criteria. See the [actual Russian lecture brief](examples/benchmarks/python-oop-lecture.json), [DOCX schema](skills/kmdstudio/schemas/document.schema.json) and [brief contract](skills/kmdstudio/references/workflow.md).

### What the engine supports

| Capability | Current scope |
| --- | --- |
| Typography and color | Semantic KDL tokens, display/body/code roles, bounded spacing and font fallback |
| Page composition | A4 flow layout, continuous columns, asymmetric sidebars, illustrated covers and paired figures |
| Native content | Headings, paragraphs, lists, tables, code, diagrams, exercises and highlights |
| Visual assets | Approved PNG/JPEG import, provenance records and optional host-generated artwork |
| Quality workflow | Source fidelity, independent validation, rendered review where available and traceable corrections |
| PowerPoint | Secondary native editable PPTX format with text, shapes, lines, tables, notes and shape-based data graphics |
| PDF | Optional Word-to-PDF path; production delivery currently blocked pending qualified renderer containment |

The generator does not require an LLM API or Internet access. The host agent is responsible for interpreting requests and choosing design decisions; model quality and available rendering tools affect the visual result.

## Quick start

Requirements: Python 3.11 or newer, an authorized local project directory and an agent host capable of reading the skill and executing local Python. No third-party Python packages are needed for the core DOCX/PPTX generation.

### Use the skill with Codex

The canonical skill is [`skills/kmdstudio`](skills/kmdstudio).

In a compatible agent session, explicitly ask it to use `skills/kmdstudio/SKILL.md`, or install a reviewed copy in the host's supported project-scoped skill directory. For Codex, consult its current [skill documentation](https://developers.openai.com/codex/skills/). Do not overwrite an existing discovery entry.

Example request after installation:

> Use $kmdstudio. Create an editable Russian-language Word lecture about Python classes and objects for college students. Use clear explanations, precise code, meaningful illustrations and contemporary editorial design. Preserve all required source facts and review the generated pages.

Skill discovery has been observed in a clean Codex workspace; autonomous activation and comparative model effectiveness remain open evaluation tasks. Other agent hosts need separate verification.

### Generate directly from a JSON brief

Run from the repository root. Choose a new output name; existing files are not overwritten.

macOS / Linux:

```bash
python3 -E -s -B skills/kmdstudio/scripts/generate.py \
  --root "$(pwd)" \
  --spec examples/benchmarks/python-oop-lecture.json \
  --output artifacts/lecture-local.docx
```

Windows PowerShell:

```powershell
python -E -s -B skills/kmdstudio/scripts/generate.py --root (Get-Location).Path --spec examples/benchmarks/python-oop-lecture.json --output artifacts/lecture-local.docx
```

See the [workflow](skills/kmdstudio/references/workflow.md) for accepted paths, design controls and optional capabilities. The output parent must exist inside the authorized root.

### Verify the project

```bash
python3 -E -s -B -m unittest discover -s tests -v
python3 -E -s -S -B tools/verify_bundle.py --presentation-artifacts artifacts/presentation
```

Optional verification and raster/PDF dependencies have separate pinned requirements. See [CI configuration](.github/workflows/verify.yml) and [security policy](SECURITY.md). Do not enable production PDF export without a qualified sandbox.

## Project map

```text
skills/kmdstudio/
  SKILL.md      portable agent workflow
  references/   design knowledge, typography, quality and security
  schemas/      bounded JSON contracts
  scripts/      generation and independent review
  assets/       reviewed visual resources
examples/       source briefs and reproducible benchmarks
artifacts/      historical candidates and rendered previews
tests/          unit and security regression checks
evals/          agent evaluation procedures
docs/           architecture, research and verification evidence
```

## Current development status

The v0.8 development implementation adds native PowerPoint support while the packaged skill metadata remains `0.7.0rc1`. The current direction is **Document Excellence**: richer editable Word composition, real typography, relevant artwork, and measurable improvements on demanding documents.

The previously verified presentation milestone recorded 60 tests, five successful CI jobs per run, seven byte-identical structured Word regressions and 32 PowerPoint slides reviewed on macOS. These are engineering and application observations, not proof of superior autonomous design performance.

- [Global capability matrix](docs/PROJECT_STATUS.md)
- [Document verification](docs/VERIFICATION-v0.7.0rc1.md)
- [Presentation verification](docs/VERIFICATION-PRESENTATION.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Roadmap](docs/ROADMAP.md)
- [Security and reporting](SECURITY.md)

Independent human design acceptance, real agent comparisons, additional Office interoperability checks and qualified production PDF delivery remain open.

## License and distribution

KMDStudio is a public development repository. A project redistribution license has not yet been approved by the owner; public visibility is not a license grant. See [third-party notices](THIRD_PARTY_NOTICES.md) for applicable component and asset terms.

---

<div align="center">

**Make the brief intelligent. Make the document editable. Make the design worth reading.**

</div>
