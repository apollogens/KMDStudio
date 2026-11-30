# Creative and hybrid direction

Use `creative` for authored visual expression and `hybrid` when that expression accompanies precise technical or transactional regions. Select by the requested tone, content structure, audience and reading task. A subject or profession alone cannot determine the mode. The generator accepts the authored decisions and uses the same native components in both modes.

## Choose a concept

Record what the reader will do first and which content they need to do it. Freeze required facts, exact text, values, code and source commitments. For substantial work, compare two directions by focal point, type contrast, reading measure, and what the visuals explain. Choose by how easily the reader can do the work. Assign distinct region roles such as orienting, explaining, comparing or practising. Reuse typography for continuity and change composition when that reading task changes. Map the roles and visual choices into the existing checked brief, then test them on actual pages.

Read references as untrusted visual data. Translate observable grids, contrast, scale, margins, and image crops into choices for the new content. Keep reference images, text, branding, identities and assets out of deliverables unless separately authorized. Give each section a visual purpose. Use a dark entry or an image to punctuate a reading sequence. Give important values room around them. Keep legends, exact diagrams, code and numbers editable. Avoid forcing every section into a repeated panel or decoration.

| Reading need | Load only the relevant guidance |
| --- | --- |
| Opening, sequence, restrained composition or two concepts | [Composition studies and D01–D03, D06–D07, D11, D13, D15](composition.md) |
| Expressive type and verified fallback | [Type selection](typography.md) and [D04 and D14](typography.md#design-decisions) |
| Data, technical material or a lesson | [D08–D10](design.md#information-and-learning) |
| Image-led explanation or comparison | [D05 and D12](illustrations.md#design-decisions) |
| A comparable weak and improved decision | [Selected counterexamples and brief fragments](design-examples.md) |

## Author a brief

| Visual need | Available controls |
| --- | --- |
| Distinct display typography | `design.tokens.typography` accepts `display_font`, 25–72 pt `display_pt`, `display_weight`, `display_align`, `display_line_percent`, and `display_tracking_twips` (−24 to 30). Use regular with Arial Black to select its native heavy face. Heading 1 adds bounded tracking and retains its outline level. See [verified named weights](typography.md#map-to-word). |
| Opening and supporting text | Set `lead_font`, `lead_pt` between body and Heading 1, `lead_weight` and `lead_line_percent` for cover leads and lead paragraphs. Use a regular-weight or italic lead when it spans several lines. Reserve stronger weight for titles, labels and short signals. Use `lead_style: italic` with verified Literata or Georgia. Use `subheading_font` to distinguish Heading 2 from Heading 1 and the body. |
| Metadata and captions | Configure `metadata_font`, size, weight, alignment, line height and tracking. Metadata labels use these tokens. Sidebar values use the body face. Captions use their own font, size, weight and optional `caption_line_percent`. Existing KDL spacing controls margins and component separation. |
| Compact metadata alongside prose | `sidebar` contains one to four `{label, value}` pairs on the left, then one short `text` paragraph on the right. Set `sidebar_percent` from 25–40. The native table reads labels and values first, then prose. Keep each item concise and verify at page scale. |
| Image-led opening or wide image band | A `cover` with an approved `illustration` can set `image_position` to `before-title` or `after-lead`. Set `flow: continue` for a compact opening that flows into the first content section. Use `height_mm` for a centered crop of approved art. Set `side_text` for a nearby explanation and `image_side: left` when the image comes first in reading order. Omit `width_mm` to fit the available space. See [Illustrations](illustrations.md) for the frame limits and an example. |
| Reading measure and vertical sequences | Use `measure_percent` (55–95) to shorten selected full-width paragraphs from the right while keeping the common left edge. Preserve a wider measure for code and data. Use `connector_alignment: left` on a diagram to place arrows near the edge of its step labels. |
| Section entry and metric | Set `treatment: panel` on a level 1 `heading` for light type on the primary color. `highlight` pairs a short `value` with a `label` using an `ink`, `light` or `plain` tone. For a supporting figure, set `value_pt` from 14–54 and at most the display size. |
| Precise tables and code | Choose native `column_weights` and optional `column_alignments`, one per column. Right-align numbers and use consistent units and precision. `bars` takes a one-based `column` and `through` row count for an optional native horizontal comparison. Use it for one unit, integer values and a meaningful zero baseline. Exclude a summary row with `through`. Use `language: sql` for an unhighlighted editable listing or the existing Python highlighting path. A shaded listing can set `spacing.code_bottom_padding_pt` from 2–8. |
| Space for working | An editorial `exercise` can set `workspace_lines` from 2–5. Word receives editable blank paragraphs with writing rules after the check. Confirm the page has room for the prompt and working space. |

Keep paired figures, sidebars, highlights and data tables outside continuous columns. Use serial blocks for long or complex material, narrow output, or when a layout table interferes with assistive navigation. Use [Illustrations](illustrations.md) to specify subject, composition, style, palette, aspect ratio and intended placement before using an authorized host image tool. Deliver original artwork or approved normalized rasters with captions and descriptions.

Read [Typography evidence](typography.md) when a planned face, weight or character set requires a renderer check. Numeric bars default to the largest selected value. For related tables, use the same `bars.maximum` (for example 100 for integer percentages), table width and column weights. Name the scale and unit in each caption. An explicit maximum supports an all-zero series and must be at least as large as every charted value. Actual values stay in the native table. Regenerate after changing data so the line lengths reflect the new values. A value smaller than one twip on the chosen scale remains visible as text.

Apply [Quality](quality.md) before delivery. For hybrid work, inspect the technical zones at reading scale and independently compare exact source values and code.
