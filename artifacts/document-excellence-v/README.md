# Dispatch exception register

| Edition | Editable Word file | Word page captures |
| --- | --- | --- |
| Frozen input rendered through IV | [DOCX](dispatch-exception-before.docx) | [Page 1](before-01.png) · [Page 2](before-02.png) |
| One layout-only correction through V | [DOCX](dispatch-exception-after.docx) | [Page 1](after-01.png) |

The task is to find an exact exception key, read its decision, and check its counts. In Word for Mac 16.115.3 the initial table breaks each key across five lines and pushes the handoff paragraph onto page 2. The correction redistributes the same table width. All three keys and all column headers fit on one line, and the handoff follows the table on page 1. Both editions use the same effective Arial, Arial Bold and Georgia Bold faces. The decision column remains the widest. The long decision still wraps normally.

An author changed only `register.column_weights` in the brief, from `[1, 4, 1, 1, 3]` to `[6, 7, 3, 3, 3]`. The key column's nominal text width after padding increased from 26.5 to 100.0 pt. Preflight reports narrow measures and possible wrapping in the first edition. The package checks and [correction record](correction.json) verify unchanged editable content. The improvements are a local matched Word result. [Challenge inputs and commands](../../examples/benchmarks/adaptive-design/README.md) · [Traceability](../../specs/001-autonomous-design/evidence.md)
