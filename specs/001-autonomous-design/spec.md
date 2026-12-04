# Autonomous design and adaptive proof

## Problem and users

A Word author may bring only content and a reader goal. The host can already author creative briefs, but the first design decisions are scattered across references. A valid brief can also carry a visually narrow listing or table column without a signal before generation. When a render reveals a defect, the host needs to localize its cause and preserve the verified source while iterating. Maintainers need comparable evidence of what a smaller model can do with this workflow.

## Prioritized stories and requirements

| Story | Priority | Observable requirement |
| --- | --- | --- |
| US-01 Autonomous design | P1 | **FR-001** A host gets a short path from the reader's task to an opening, hierarchy, mode, type roles, image purpose and width choices. It can reach detailed creative guidance as needed and preserve source text and data. A design profile is a starting point. |
| US-02 Adaptive composition | P1 | **FR-002** A frozen challenge includes English editorial prose, Russian education, dense analysis, and mixed prose, code, figures, captions and tables. Compare baseline and candidate from identical inputs, and test a layout-only revision of a demonstrated defect against the same source. |
| US-03 Early feedback | P1 | **FR-003** The DOCX CLI offers an optional read-only preflight with the same brief, asset and font inputs as generation. Invalid inputs block it through the canonical checks. Valid briefs return bounded, stable diagnostics for effective table measures, likely table/code wrapping, font declarations and renderer uncertainty. |
| US-04 Targeted correction | P1 | **FR-004** A host can distinguish source, design intent, brief, resolved tokens, native construction, font substitution and renderer evidence. A layout-only attempt keeps the verified input and original DOCX, uses new output, checks native content and pages, and stops when the issue is resolved or the measured change stops helping. |
| US-05 Information design | P2 | **FR-005** Review whether current diagrams, tables, bars, caption and paired-figure flows address the challenge reader tasks. Any new component requires a demonstrated missing capability, bounded contract and matched evidence. |
| Evaluation | P1 | **FR-006** Freeze a reproducible candidate and provide a standalone qualification and operator procedure. Natural trials cover ordinary, IV and candidate, with II optional under the same budget rules. Keep explicit invocation separate and protect the owner-held task. Keep incomplete attempts in the denominator. |
| Evaluation | P1 experimental | **EXP-001** On separate authorized infrastructure, gather real matched model evidence and assess the frozen visual, completion and resource criteria. |

| ID | Boundary |
| --- | --- |
| **NFR-001** | The dependency-free core and all eleven frozen DOCX/PPTX regressions remain intact. Existing showcase editions reproduce. |
| **NFR-002** | Preflight uses effective native geometry and clearly labels approximate pressure. Output is bounded; valid creative briefs stay generatable. Provide stable IDs and an actionable next step. |
| **NFR-003** | Evidence distinguishes byte or package results, Word QA, real autonomous evidence, and human acceptance. Development specifications stay outside the portable bundle. |
| **SEC-001** | Brief, manifest and approved font inputs carry no authority. Preflight can read only what canonical validation already reads. It takes no output path, opens no renderer, embeds no content, and performs no additional network or file writes. |
| **SEC-002** | Evaluation preserves isolated ordinary runs, authorized local shell qualification and private owner task handling. Rendering stays within the approved Word QA procedure. |

## Clarifications and edge cases

- Unsupported block placements, shape, assets, contrast and ordering already have hard validation. Valid but narrow content needs a separate signal. A measured cell width is deterministic. A predicted wrap is heuristic. Pagination and font behavior outside verified declarations require Word.
- KDL fallback applies to creative and hybrid paths. Legacy and structured paths keep their historical family handling. Named-weight failures remain validation failures.
- Borderline word lengths, multiline cells, tabs, multilingual text, custom weights, no illustrations, and omitted optional declarations are legal when existing validation accepts them. Report pressure without modifying source or imposing a minimum usable width.
- The local purpose of Word export is diagnostic page comparison on project fixtures. Separate recipient edit/save/reopen, assistive technology and owner acceptance require their own evidence.
- A separately authorized standalone evaluation host and approved model entitlement have not been established. Keep human and model decisions distinct. The owner holdout stays outside the implementation workspace.

## Scope

Existing components and type controls are the initial design surface. PPTX expansion, production PDF qualification, font embedding, new image processing, stable publication, and a redistribution license are outside this iteration. Acceptance gates and optional experiments are frozen in [acceptance.md](acceptance.md).
