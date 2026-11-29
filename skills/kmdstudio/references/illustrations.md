# Illustrations

Choose an image when it shows something that readers need to observe, such as surface detail, spatial context or visual comparison. Identify the teaching or editorial job, subject, crop, focal point, lighting, aspect ratio, and intended placement before generating or selecting an image. Ask for unlabeled artwork and keep exact diagrams, code, quantities and notation in editable Word content. Use the host's image generation only with authorized inputs and transfers. Review the actual image against the source and the brief.

The optional importer accepts static local PNG and JPEG files in the approved workspace. In an isolated Python environment install the pinned wheel with `python -m pip install --require-hashes --only-binary=:all: -r <skill>/requirements-raster.lock`. Run the decoder in an operator-approved environment with restricted files, network, memory, and execution time.

```text
python -E -s -B <skill>/scripts/import_raster.py --root <absolute-workspace> --input source.jpg --output figure.png --id local-figure --origin authorized-local --credit "Source and permission reference"
```

Use `host-generated` for host-generated artwork and record the generator and source or rights reference in the credit. The CLI accepts up to 8 MiB and 8 million source pixels with an edge limit of 4,096. It applies EXIF orientation and exports a static RGB or RGBA PNG with no auxiliary chunks. Output fits within 1,600 pixels per edge and 768 KiB. It downsamples as needed. It does not apply embedded color profiles. Review the normalized image for color changes, cropping, artifacts, and approved content.

Save the printed receipt as UTF-8 JSON without a BOM. A trusted operator can combine up to three receipt entries, review the resulting manifest, and record its SHA-256 through a trusted channel. Supply both `--asset-manifest <relative-manifest.json>` and `--asset-manifest-sha256 <approved-hash>` to `generate.py`. Compute the digest after review. The brief selects figures by ID only. Hashes tie the generation run to reviewed bytes. Source credits and source hashes are operator records of provenance.

Use `align: "left"` to line up a figure and its caption with nearby text, or `"center"` to center both. The caption explains the image's purpose. Alternative text describes its meaningful visual content. Both are editable in Word. Check the rendered page for legible detail and the caption next to the figure.

In structured mode, set `width_mm` for figures and cover illustrations. Creative and hybrid briefs can omit the width to use the available space, up to 165 mm. Without `height_mm`, the image keeps its natural aspect ratio and automatic width also fits the height limit. Set `height_mm` to use a centered native Word crop. It must be 15–110 mm on a cover, 15–82 mm with side text, or 15–155 mm for a standalone figure. A crop retains at least 25% of the image on each axis. Check the actual frame in the target Word application, particularly when the subject is off-center or other renderers might handle the crop differently.

For a short beside-image explanation in creative or hybrid mode, set `side_text` and optionally set `image_percent` (30–65, defaults to 40). Put the idea the reader needs first in the left cell. `image_side: "left"` reads the image, caption and then explanation. The default reads the explanation, image and then caption.

```json
{
  "id": "joint-detail",
  "kind": "figure",
  "asset": "local-joint",
  "alt": "A horizontal rail meets an upright at a square joint.",
  "caption": "The shoulder of the joint rests on the upright.",
  "height_mm": 58,
  "image_side": "left",
  "image_percent": 50,
  "side_text": "Inspect the shoulder before checking the fastener."
}
```

## Design decisions

| Card and occasion | Decision and supported controls | Avoid | Verify |
| --- | --- | --- | --- |
| D05 Image as structure, when a visual introduces or explains the subject | Choose the role first: cover, concept, editorial view, explanation, comparison, transition or detail. Specify subject, reader task, focal point, medium, palette, light, crop, aspect and placement. Use `cover.illustration` and `image_position` for an image-led entrance, a wide `figure` for details, or `figure.side_text` for close explanation. | Reusing a generic banner or asking a generated image to supply exact charts, code or notation. | The chosen crop still shows the intended detail at the actual width. Caption and alt identify its contribution. |
| D12 Image comparison, when differences between views matter | Match orientation and width across consecutive `figure` blocks. Use a common caption pattern and tell the reader which feature to compare. Use a larger image only where a change in scale has a purpose. | Arbitrary scale and ambiguous captions. A paired figure means prose with an image, with no native two-image comparison row. | Check each caption, crop and image digest against its source. Ensure comparable detail and a meaningful serial reading order. |
