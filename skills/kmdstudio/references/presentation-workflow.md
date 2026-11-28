# Editable PowerPoint workflow

Use [Presentation design](presentation-design.md) to plan the audience, slide messages, evidence, viewing context and closing. Preserve required facts in native slide content unless the owner approves moving them to presenter notes. Use the separate [presentation schema](../schemas/presentation.schema.json). Original text, exact code, source values and image descriptions are editable or recorded in their native properties.

Use an absolute approved workspace and relative input/output paths following [Security](security.md). The default canvas is 960 by 540 points. Coordinates and sizes are integer points from the top left. Each slide and item has a globally unique stable ID. A slide has one title before its other semantic objects. Use item order as the intended reading and stacking order. Add a purpose-specific notes string where needed. Choose the resolved design mode and KDL profile. Optional KDL color and font tokens override profile defaults. Use `--available-font` to declare supported optional families only after checking target renderer faces. The default slide code face is Courier New. Confirm the actual font in rendered output.

Use native text and code boxes, title placeholders, rectangles, lines with optional arrows, tables with a header row, or reviewed PNG pictures with meaningful alternative text. Image crops are left, top, right and bottom fractions measured in thousandths of a percent. Preserve the resulting aspect ratio. Fill the canvas with a slide background or an explicit edge-to-edge image. Use `layer: true` on a preceding rectangle or image to allow deliberate layering. Keep text over a containing solid color with sufficient contrast. Avoid overlapping semantic content. For a data graphic use proportional native shapes, editable numeric labels with units, and a readable data summary. Edit the brief and regenerate to keep geometry synchronized with updated values. Embedded chart workbooks and native chart objects are outside this profile.

Write a new output with the canonical skill. An explicit `--format pptx` and a `.pptx` output select the same route. Reviewed PNG manifests use the same options as Word.

```sh
python -E -s -B /path/to/kmdstudio/scripts/generate.py \
  --root /path/to/workspace --spec deck.json --format pptx --output deck.pptx
python -E -s -B /path/to/kmdstudio/scripts/review_pptx.py \
  --root /path/to/workspace --spec deck.json --input deck.pptx
```

The review command needs the same approved manifest and available-font arguments used for generation. The closed package profile applies to freshly generated files. Recheck source fidelity, visual fit, contrast, intended reading order and alt text separately after editing in PowerPoint. The CLI has no runtime network or presentation dependencies and writes no presentation PDFs. Use an authorized rendering host to inspect every slide when available.
