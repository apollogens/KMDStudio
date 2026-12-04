# Review and correction records

1. Freeze the source facts, reading order, code, data and acceptance criteria. Generate to a new path and run the content, structural, editability and security gates. A mandatory failure blocks delivery.
2. Use an authorized renderer to inspect every page and zoom into the parts that carry the most information. Identify the first thing a reader needs, what should stay together, and which space serves a break in the reading sequence. Record actual application, preview, or markup evidence for each issue.
3. Record a stable ID and page or block for each issue. Use `fidelity`, `structure`, `security`, `editability`, `accessibility`, `layout` for deterministic or application evidence. Use `visual` for visible defects and `art-direction` for preferences. The latter can be accepted as an observation with an explicit reason. Use the diagnosis table to pick one testable change and record the suspected cause with the evidence.
4. Generate the revised brief to a new authorized path, repeat the mandatory checks and compare the same issue in both renders. Keep each brief and DOCX. Record the change and observed result, including reflow on adjacent pages. Keep visual findings open if rendering is unavailable. Stop when the defect clears or the revision brings no improvement. Resume only if new evidence supports a different correction, up to three corrections after the initial stage.
5. Deliver after the mandatory gates pass. Keep validated source changes explicit and compare the deliverable against the frozen source. Distinguish Word's structure and accessibility checker results from actual keyboard or screen-reader use. A serial sequence of label, value and related paragraph is available when a layout row interferes with access.

## Diagnose the defect

| Suspected origin | Evidence and correction |
| --- | --- |
| Source | Compare the questioned fact or wording to the authorized material. Resolve a source discrepancy and record it as a source correction before changing text. |
| Design decision | Compare the first visible emphasis or group with the reader's task. Move emphasis or change the region's treatment while preserving its content and reading order. |
| Brief | Check local controls first. An explicit `new_page` can separate a short lead from its schedule. Try removing that break and inspect both pages. |
| KDL resolution | Compare the profile, density and overrides with resolved roles and dimensions. Correct the responsible token and check other regions using it. |
| Native construction | Compare the generated OOXML with the resolved brief. If an expected keep, width or style property was emitted incorrectly, record a reproducible generator defect and regenerate from the corrected generator. |
| Font substitution | Compare requested, resolved and effective faces. Use a verified available face or the configured fallback, then check glyphs and reflow. |
| Word rendering | With the expected markup and faces in place, record the Word build and affected pages. Try a supported flow change with the same renderer and inspect the result. |

The [record schema](../schemas/quality.schema.json) uses relative paths and SHA-256 for the brief and DOCX at each stage. Number stages from 0. For layout-only revisions, use `scope: layout-only` to verify exact native body text order, figure descriptions and image bytes across stages. Compare source commitments and running text separately. `source-correction` permits text changes and requires a separate comparison against the source. Mark `outcome` as `pass`, `partial` or `blocked`. `pass` requires a recorded final inspection. The checker verifies evidence references, native body text and record consistency. Human authorship, independent review, visual quality and the other mandatory gates each need their own evidence.

```text
python -E -s -B scripts/review_quality.py --root ABSOLUTE_WORKSPACE --record RELATIVE_RECORD.json
```

## Human review rubric

Report defects separately from preferences. For each applicable row, use 1 when the problem obstructs the reading task, 2 when the task can be completed with noticeable friction, and 3 when the intended task is clear and easy. Point to a page or block and describe the evidence. `N/A` is valid. Keep brief identity and revision labels hidden when comparing candidates.

| Review areas | What a 3 looks like |
| --- | --- |
| Shared fidelity, accessibility and editing | Required facts, units, code and assets remain available in reading order. Native semantics support navigation. Run safety and fidelity as mandatory gates independent of the rubric. |
| Structured readability and navigation | A reader locates a decision, follows a procedure, or checks a data row with predictable labels and structure. |
| Creative hierarchy and rhythm | A reader sees the intended entry point, follows the main sequence and understands why scale, images and gaps change. Detail type and primary imagery remain usable. |
| Hybrid coherence and technical precision | Editorial cues help readers transition into the exact source material. Code, tables and diagrams remain legible, consistent and reusable. |

Record preferences and their rationale separately. XML, page counts and pixel measurements can supply evidence about specific properties. Professional design acceptance requires human judgment.
