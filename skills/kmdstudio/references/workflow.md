# Brief and local workflow

## From request to design

1. **Find the reader's first task.** Bring the decision, question, instruction, or subject they need first into focus. Keep required text, data and code exact. Give later regions a job such as explaining, comparing or practising.
2. **Choose the mode.** Respect an explicit choice and resolve `auto` before writing the brief. Use `structured` for familiar flow and predictable navigation, `creative` for a distinct editorial experience, or `hybrid` when that experience frames exact technical or analytical material. An absent mode selects `structured`. Use [Design](design.md) for profile starting points and [Creative direction](creative.md) when the composition needs a concept or editorial controls.
3. **Set hierarchy and measure.** Give the opening one dominant element. Use heading, body, caption and code roles consistently. Keep long headings, listings and wide tables in full-width flow. Consider columns for compact flowing prose and a paired figure for a short nearby explanation. Use an image where the reader needs to see something specific and keep the caption close. Open [Planning](planning.md) for narrow regions or visual references and [Typography](typography.md) for deliberate type contrast or font checks.

## Validate and generate

The [JSON Schema](../schemas/document.schema.json) describes the authoring shape. The Python validator enforces the same structural subset and checks cross-field invariants. A generator run uses a trusted project directory and distinct relative paths under it. Create the output parent first. The generator refuses overwrites.

```powershell
python -E -s -B skills/kmdstudio/scripts/generate.py --root (Get-Location).Path --spec examples/python-oop-lecture.json --preflight
python -E -s -B skills/kmdstudio/scripts/generate.py --root (Get-Location).Path --spec examples/python-oop-lecture.json --output artifacts/draft.docx
python -E -s -B skills/kmdstudio/scripts/render_pdf.py --root (Get-Location).Path --spec examples/python-oop-lecture.json --output artifacts/draft.pdf --renderer 'C:/trusted/LibreOffice/program/soffice.com'
```

Run the optional read-only DOCX preflight with the same asset manifest, digest and available font declarations as generation. Fix validation failures first. Use reported widths and advisory IDs to choose where to inspect crowded tables, code or type. Advisories leave exit code 0. Check actual wrapping, pagination and effective fonts in Word.

The PDF command requires [the pinned optional package](../requirements-pdf.lock) and host containment. It builds and verifies its input again in an isolated temporary working directory. For ordinary generation, invoke only the format commands the user requested. A visual review and a user-facing publication decision remain separate from either command's structural result.

## Brief fields

- `purpose`, `audience`, `language`, `title`, and optional `subtitle` describe the assignment. A language such as `ru-RU` also sets the Word proofing language.
- Set `word_compatibility: "modern"` when targeting tested modern Word behavior. This requests Word compatibility mode 15. Verify pagination and the intended Word feature in the target version. Omit the field for established output behavior.
- `design.profile` selects a KDL visual direction. Optional `density`, `tokens`, `header`, and `footer` refine it. Tokens override the resolved profile and density values. Use the schema for bounds and [Design](design.md) for selection rules.
- `formats` lists DOCX, PDF, or both in lowercase. `acceptance.required_ids` binds source commitments to `blocks`. Give each block a different lowercase ID. Use acceptance criteria for the page count, content, readability, and audience needs that a reviewer can observe.
- Blocks appear in reading order. A cover comes first and separates itself from subsequent content. Use level 1 and 2 headings in order. Set `chapter: true` on a level-1 heading for a ruled introduction. Set `new_page: true` only for an intentional page boundary after content.
- Use `layout.columns` for ordered ranges of at least two flowing blocks. Each range uses inclusive `from` and `through` IDs. Leave a full-width block between ranges. Keep any leading heading and its following text together within the range. After checking a rendered stagger at the top of a balanced region, set `heading_before_pt` (0–20) on the range when its first block is a non-chapter heading. It adjusts that opening heading's space above and preserves the native outline. Check both columns after reflow. See [Planning](planning.md) for width and reading order.
- A cover can include one `illustration` with `asset`, `alt` and `caption`. Use a short cover lead. In structured mode, supply `width_mm`. In creative or hybrid mode, omit it to fit the image in the available space. Set `height_mm` when a centered crop serves the reader. A figure can use `side_text` for one short paragraph beside the inline image. The default assigns 40% of the width to the image. Creative and hybrid briefs can set `image_percent` and use `image_side: "left"` to place the image and caption first in reading order. The usual manifest or packaged asset rules apply.
- `paragraph.role` can be `lead`, `note`, or `emphasis`. In creative or hybrid mode, use `measure_percent` (55–95) on a full-width paragraph to shorten the line from the right. `callout.tone` can be `definition`, `info`, `success`, `warning`, or `takeaway`. Meaning should be explicit in the text. For a printable checklist, use `list` with `ordered: false` and `checklist: true`.
- Use `table.column_weights` for proportional column sizes. `presentation: "comparison"` requires two columns. In creative or hybrid mode a captioned table after a diagram uses the component gap above its caption. Follow [Illustrations](illustrations.md) for figure width, alignment, captions, and alternative text. Diagrams remain editable sequences with short labels and text. Code accepts `python`, `sql`, or `text` and preserves indentation and tabs.
- Use `keep_lines: true` on a paragraph of up to 640 characters that needs to stay intact. Use `keep_rows: true` on a short table with at most three data rows and 900 total cell characters. Leave wide prose, code and dense tables free to flow across pages.

```json
{
  "profile": "technical-modern",
  "density": "balanced",
  "tokens": {"typography": {"code_pt": 11}, "spacing": {"margin_mm": 23}},
  "footer": "Python workshop"
}
```

Existing `version: 1` briefs with `design.direction`, `palette`, `typography`, and `spacing` remain accepted. Those values retain their color, font, and spacing roles. Shared component refinements can change pagination. To adopt KDL, replace the design object with a profile and add only the overrides required for the document. Keep all content, IDs, and acceptance criteria.

Use the [quality gates](quality.md) to select a verified delivery file.
