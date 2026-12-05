# Architecture

KMDStudio is a skill folder plus an offline document generator. The host agent performs intake, editorial analysis, clarification, and art direction. The structured brief carries design decisions and editable content. It has no authority over execution or filesystem policy.

```text
Authorized sources -> Host analysis and art direction -> Bounded JSON brief
                              |
Authorized PNG or JPEG -> Optional decoder -> Reviewed PNG and pinned manifest
                                                         |
Bundled icons --------> Verified asset IDs --------------+
                              |
      Brief and assets -> Native Word layout and OPC writer
                              |
                  Package, content and metadata verification
                              |
                           Editable DOCX
                              |
        Optional isolated LibreOffice -> Static PDF validator
```

| Responsibility | Implementation |
| --- | --- |
| Entry points and operator paths | `generate.py`, `render_pdf.py`, and `guard.py` |
| Design knowledge and art direction | `SKILL.md` routes creative and hybrid work to a concept workflow. On-demand references map design decisions to existing brief fields and observable acceptance. The development research atlas and benchmark renders live outside the skill. |
| Design data and semantics | `document.schema.json` defines one brief. `spec.py` validates design and composition, and calls `design.py` to resolve KDL defaults, density, overrides, color contrast and editorial font substitutions. The host resolves `auto` to `structured`, `creative` or `hybrid` before writing the brief. The CLI defaults absent modes to `structured`. |
| DOCX preflight | `generate.py --preflight` shares guarded input loading and KDL resolution with generation. `preflight.py` reads resolved measures from native layout calculations and reports bounded geometry, estimates and renderer questions. |
| Illustrations | `import_raster.py` optionally normalizes authorized PNG and JPEG data using Pillow. The standard library checks normalized bytes and the operator-pinned manifest in `raster.py`. |
| Deterministic components and Open Packaging Convention profile | `layout.py`, `ooxml.py` |
| Release gates | `review_docx.py`, PDF object graph validation, and actual page inspection when available |
| Review trace | The optional `review_quality.py` checks bounded local records, file digests, native text and layout-only preservation. It uses the same workspace, archive and content checks for those operations. The normal DOCX CLI remains the mandatory generation gate. |
| Provenance | Package manifest, notices, and hash-pinned optional or development requirements |

The scope is a configurable A4 canvas with twelve native block types. A brief can mark inclusive prose ranges for continuous two-column sections. Wide material stays in the normal flow. Creative and hybrid briefs can use profile-free KDL, paired layouts with selected proportions, compact metadata rows, display values and high-contrast section entries. They reuse the same figure, cover, table, exercise and code paths. A cover can place approved wide artwork before or after the main title group. Editorial figures and cover illustrations can size to the available region and use a native inline crop. Image-first pairs put the image and caption in the first Word cell. Local paragraph measure and diagram connector alignment reuse native paragraph properties. Adjacent editorial tables are separated by a native paragraph so Word preserves their independent grids.

Python tokenization emits semantic syntax roles and preserves all source characters. Plain and SQL listings keep exact text. Independently parsed output verifies text, bookmarks, section boundaries, figures, running text, paired cell geometry, selected paragraph and table roles, and editorial style settings. The host verifies source fidelity and rendered pages. Optional font declarations are reviewed operator inputs at the CLI boundary. The core uses fixed fallback families and does not add font paths, external font relationships or embedded fonts.

The generator uses an allowlisted namespace and part profile and publishes via an exclusive hard link from a flushed staged file on the same volume. NTFS and similarly capable filesystems support this publication path. Output validation remains independent from construction even though it runs before publication. Optional export bounds the PDF cross-reference table, object graph and page tree. Pagination depends on the target application's font metrics and Word layout behavior. Preflight exits with a validation error for invalid briefs. Valid briefs may report measured column geometry, heuristic table or code wrapping, resolved fallback choices, and undeclared optional typefaces. Measurements describe nominal OOXML geometry. Rendered text widths and line breaks require the target application. Preflight has no output path or renderer and leaves valid generation behavior unchanged.

The explicit `word_compatibility: "modern"` option adds one fixed internal settings part, its content type and its relationship. The parser checks the exact tree, attributes and relationship. Omitting the option preserves the previous package layout and the structured regression bytes. Word mode selection and any accessibility result remain application observations.

Creative and hybrid refinements add a continuing cover and unshaded highlight variant to the existing components. Optional data bars reuse the existing data grid, fixed cell widths and native paragraph border vocabulary. Exact values remain in editable paragraphs. The parser checks each decorative stroke and validates its geometry from the table and source cells. Any update to the series is authored in the brief and regenerated. The Windows host font probe and Word diagnostics run outside the portable core.

A manifest supplied through CLI options establishes which illustration bytes the operator approved. Briefs name assets by ID. The optional native decoder runs before generation and outside the dependency-free core. Its output is bounded and rechecked before use. Asset IDs keep the same brief usable when reviewed inputs move together with their workspace.

An editorial list can opt into the KDL component gap before its first item.
The DOCX verifier checks the native spacing property against the brief and
resolved design. The list continues to use the ordinary numbering, paragraph
styles and editable content. [Matched Word evidence](../artifacts/document-excellence-iv)

## Presentation branch

`generate.py` routes `.pptx` output to `presentation.schema.json`, `presentation_spec.py`, `pptx.py` and `review_pptx.py`. The canvas and z-order belong to the presentation brief. KDL palettes, design strategy, typography policy, the verified raster manifest, bounded parsing and exclusive local publication are shared.

The presentation writer uses a fixed master, layout and theme with ordered native DrawingML objects. Slides carry a title placeholder and editable text, code, diagrams, figures or tables. Speaker notes use native notes parts. The verifier follows the actual package graph and compares editable content and geometry to the validated brief. It can run separately against a generated file through a read-only CLI. Native proportions and labels support shape-based data graphics. [Backend decision](PRESENTATION-BACKEND.md) · [Presentation workflow](../skills/kmdstudio/references/presentation-workflow.md)
