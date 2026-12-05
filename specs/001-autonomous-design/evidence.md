# Verification evidence

## Baseline

- Local branch, remote ref and PR #2 head agreed at `18c2c1ef125fbd13cd09e6a0e0fd14dc2804668a`. The branch was reviewed in a detached worktree because the user's original checkout contains local changes.
- The baseline suite ran 82 tests successfully. The portable ZIP contained 40 files and 107,606 bytes and reproduced all eleven frozen outputs and the five showcase editions. Its SHA-256 was `900f988a4d3835e7874aa457aa83296b2fa32a972a30a59f4269214093999e1d`.
- Hosted job evidence confirms successful Ubuntu 3.11 and 3.15, Windows 3.11 and 3.15, and macOS ARM64 3.11. [Baseline PR CI](https://github.com/apollogens/KMDStudio/actions/runs/47366117015)
- The bilingual READMEs and asset-free quick start are present. The core declares no project dependencies. The baseline design resolver has six profiles and three brief modes. There are fifteen decision cards, five composition studies and seven locally qualified families across 21 faces. [IV verification](../../docs/DOCUMENT_EXCELLENCE_IV.md) · [Type library](../../docs/TYPE-LIBRARY.md)

## Analysis before implementation

The specification, plan, acceptance gates and task list were committed before the production edits. A read-only cross-check matched all twelve requirement IDs to seven tasks. Each of six acceptance gates has a test or inspection below. The independent reviewer identified DOCX-only format parity and mode-specific font resolution. The implementation uses the same workspace, manifest, schema, semantic and KDL operations. Diagnostic estimates have no authority over document generation.

## Requirement traceability

| Requirement | Task | Test or inspection | Evidence | Status |
| --- | --- | --- | --- | --- |
| FR-001 | T-03 | Inspect initial Word routing on dispatch and educational cases, validate skill metadata | Reader task, emphasis, mode, measures and role choices precede specialist references. [Workflow](../../skills/kmdstudio/references/workflow.md) | PASS |
| FR-002 | T-01, T-04 | Match DOCX and Word pages, repeat layout-only correction | Four same-input editions and one targeted stress example. [Challenge](../../examples/benchmarks/adaptive-design/README.md) | PASS |
| FR-003 | T-02 | CLI contract tests on geometry, code, font declarations and validation | Stable diagnostics with shared gates. [Preflight tests](../../tests/test_preflight.py) | PASS |
| FR-004 | T-03, T-04 | Inspect correction routing and re-run quality checker | One observed correction, exact source and independently checked native widths. [Review workflow](../../skills/kmdstudio/references/review.md) · [Retained record](../../artifacts/document-excellence-v/correction.json) | PASS |
| FR-005 | T-04 | Inspect sequences, captions, analytical flows and known bar examples | Current components cover these reader tasks. The Word defect cleared with existing weights. [Challenge](../../examples/benchmarks/adaptive-design/README.md) | PASS |
| FR-006 | T-05 | Exercise arm order, host gating, failure evidence, checksums and operator commands | Three-arm default, optional pinned II, separate explicit invocation and private holdout. [Standalone pilot](../../evals/README.md#document-excellence-v-pilot) | PASS |
| NFR-001 | T-01, T-07 | Test dependency-free extraction, exact regressions and showcase gates | Eleven frozen outputs and five retained Word editions reproduced. [Local checks](#local-checks-and-frozen-package) | PASS |
| NFR-002 | T-02 | Repeat bounded output, actual native measures, no aesthetic rejection | Twelve diagnostics plus optional omitted count and renderer note. [Preflight tests](../../tests/test_preflight.py) · [Word evidence](../../artifacts/document-excellence-v/README.md) | PASS |
| NFR-003 | T-01, T-07 | Compare ZIP scope and evidence categories | Runtime-only bundle. Word and pilot evidence reported by capability. [Local checks](#local-checks-and-frozen-package) | PASS |
| SEC-001 | T-02, T-07 | Path, profile and manifest rejection, direct CLI without bytecode writes, independent diff review | No output path, renderer, network or filesystem writes in preflight. Existing validation and publication contracts exercised. [Preflight tests](../../tests/test_preflight.py) | PASS |
| SEC-002 | T-04, T-05, T-07 | Read-only Word diagnostic, simulated smoke and arm ordering, private owner procedure | Runner and Word gates exercised. Host-wide read isolation and operator qualification require the real standalone host. [Pilot](../../evals/README.md#qualify-the-host) | PARTIAL |
| EXP-001 | T-06 | Real matched turns, rendering, blinded scores and trace metrics | No separately authorized standalone shell-enabled host. Zero comparison cases or owner holdouts run. [Pilot](../../evals/README.md#document-excellence-v-pilot) | BLOCKED |

| Gate | Inspection | Status |
| --- | --- | --- |
| AC-001 | Full local suite and clean package against eleven regressions and the five Word editions | PASS |
| AC-002 | All five jobs on the candidate PR head. Use the live, revision-specific status in the PR check rollup. [Hosted checks](https://github.com/apollogens/KMDStudio/pull/2/checks) | Tracked in PR |
| AC-003 | ZIP scope, dependency-free preflight and positive/negative CLI tests | PASS |
| AC-004 | Byte-identical four-document comparison and recorded same-source table correction in Word | PASS |
| AC-005 | Targeted instruction review, independent code and package inspection and requirement coverage check | PASS |
| AC-006 | Frozen archive, deterministic checks, smoke gate and operator instructions | PASS |

## Word inspection

Word for Mac 16.115.3 on Apple Silicon opened the generated copies read-only. IV and V produced identical DOCX bytes and identical full-page PNGs on the same host for each frozen input.

| Fixture | Brief SHA-256 | Shared DOCX SHA-256 | Pages |
| --- | --- | --- | --- |
| Edge of the water | `299e054a94e30a45739bbccb22daafa02af861316b40b29eebf4681cc5c57fc6` | `daa4ce32fe2ca94209e703613a9811ed37f9905c777f0800922aa86541ef4dfd` | 6 |
| Rolling window | `fe1c477076fbebcfb559906456612b0bfff4a9fdf325c597f71cc8a78616fbbe` | `3396819bc1ea91d3620e7a9e6f350684a786949d1926b58aa2bc4df7c494a6ce` | 2 |
| Dispatch readiness | `5f8e467a4d58862769927f78a65f700d810082be235aa35acd512fabbd961396` | `b3e47394f0c081dc8f838e674919fe1166edd8988958aa83b64547c2c93b10f9` | 2 |
| Networking | `4a314ed6ccb6d7d931f4903a90da601d8c4110d7de590ac9120a28749879fe36` | `f15a74af211275a2939ae7ec6ef5c8002baf7837addf05aa351909f5dd060617` | 9 |

The additional stress case identified three narrow measures and two probable wraps. An author changed a single brief field. Word moved the handoff from page 2 to page 1 and fit each exception key and header on one line. The unchanged input also produced identical DOCX under IV and V. Independent inspection normalized only native table grid and cell widths. The resulting document XML matched exactly and all other package parts were byte-identical. [Before and after](../../artifacts/document-excellence-v/README.md)

## Local checks and frozen package

- CPython 3.11.18 verified the local suite, deliberately including dependency-free preflight and security regressions. Ruff, link checks, installed dependency consistency and the installed-tool OSV check passed. The independent reviewer found and rechecked the direct-CLI bytecode issue. The broader release security review remains NOT RUN.
- The first Windows 3.15 run exposed ZIP compression differences in a new Word sample. The correction test now compares all extracted package parts byte for byte and still verifies the retained archive digests. The eleven pre-existing frozen assertions retain their original comparison.
- The [V archive](../../artifacts/document-excellence-v/kmdstudio-document-excellence-v.zip) was built from `27437c044c368712232e68910893df4f13198b80`. It contains 41 runtime files, 110,274 bytes, and SHA-256 `ecfbe87e8da85e541c2c6fcc11e3ea343efe51255ab12f7e8f25d57a1029e9cb`. IV rebuilt on CPython 3.11.18 with zlib 1.2.12 and matched its documented hash. The case set is pinned in the operator guide.
- The entry point fell from 1,832 to 1,589 bytes. The entry point plus fourteen references grew from 67,462 to 69,256 bytes. The common Word route through security, workflow and quality grew from 14,560 to 15,302 bytes and the specialist type route is now conditional. Those are file sizes.
- Twenty interleaved subprocess samples per operation on the stress brief, including Python startup, gave medians of 103.9 ms for IV generation, 106.9 ms for V generation and 93.2 ms for V preflight. Observed ranges were 67.2–173.8, 67.7–177.2 and 59.7–165.4 ms respectively. The ranges overlap and the sample is local. Agent tokens, reference reads, tool calls, correction attempts and task time remain unmeasured.

Overall acceptance is **PARTIAL**. The real standalone gate is BLOCKED. Model comparisons, owner holdout, human visual acceptance, recipient font interoperability, editing and assistive-technology checks are NOT RUN for V. Qualified production PDF and stable release decisions remain open.
