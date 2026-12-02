# A Doorway in the Rain

[A Doorway in the Rain](a-doorway-in-the-rain.source.md) is an original English field publication. Its reader is a design student or civic space observer preparing a repeatable, short record of an entrance.

## Art direction

| Direction | Composition and purpose |
| --- | --- |
| Evening field journal | A large two-line serif title introduces a cobalt and amber scene. Technical drawings then isolate the rainline and door sweep. Quiet prose, a comparative ledger and a practical record each use a different reading pattern. |
| Survey notebook | A repeated narrow observation column faces one diagram or record per page. The grid tightens cross-references but gives the scene and the final instructions similar weight. |

The journal direction leads with a recognizable place, then makes each abstraction answer a question. Cormorant Garamond gives the title and section openings strong stroke contrast. Literata Italic is reserved for brief observations. Golos Text in regular and bold carries sustained prose, captions and the ledger. A shared text edge and limited palette hold the pages together as widths change. The two-column passage pairs comparable prose with native Word reading order. Captions, ledger, headings and the field record remain native text. The three illustrations are raster figures with alternative descriptions.

| Page | Reader task and hierarchy |
| --- | --- |
| 1 | Recognize the fictional entrance and the field task. One large title and one dominant illustration set the scene. |
| 2 | Locate the rainline from a section, then choose a viewpoint that can be described to a second observer. |
| 3 | Compare the mat with the interior floor in two native columns, then apply one sketching method to both. |
| 4 | Locate a person’s waiting position relative to the door sweep in plan. |
| 5 | Compare two watches in a numeric ledger and interpret the limits of the data. |
| 6 | Prepare and check a repeatable field record. |

## Art provenance

- [Rain at the entrance](assets/rain-entrance.png) is an original fictional illustration generated with built-in OpenAI ImageGen and normalized with the pinned KMDStudio importer. Prompt follows.
- [Canopy and doorway section](assets/rainline-section.png) and [door sweep plan](assets/door-swing.png) are original diagrams constructed from simple geometric shapes for this publication. Their elements depict the frozen synthetic source. Both were normalized with the same importer.
- The [reviewed asset manifest](assets/a-doorway-in-the-rain.json) records original and normalized SHA-256 values. Generation pins it to `332599cca82531c2a272329e818ebc46883c5e14778157a0c2e966dfbfad33d9`.

> Use case: illustration-story. Asset: original cover illustration of an independent design field journal, no typography. Create a landscape 3:2 two-color editorial risograph print. The scene is a fictional modest civic reading room entrance during rain, seen obliquely from just outside under the canopy. An aluminum double glass door with a flat pale mullion sits right of middle, its near leaf closed. Above, a flat metal canopy drips from its sharp front edge. The door glows butter-yellow against rich cobalt and near-black aubergine-blue lamplit rain. A dark rectangular inset interior mat is just visible beyond the glass. The diagonal seam where the damp gray paving meets the threshold leads in from the left foreground. Strong black and indigo shadows, decisive off-center geometry, precise architectural shapes, limited palette with visible paper grain, no photorealism, no generic neon glow. Keep the entrance, canopy edge and foreground all in view, distinctly legible as the composition. No lettering, numbers, watermarks, added framing, construction labels, person or signage. Render it flat as original art to print within the publication, not a document mockup.

## Reproduce

From the repository root with Python 3.11+ and the [verified fonts](../../docs/TYPE-LIBRARY.md) visible to a newly opened Word session. Use fresh output names. The CLI runs independent package, content and editability checks before publishing.

```sh
python -E -s -S -B skills/kmdstudio/scripts/generate.py --root "$PWD" \
  --spec examples/showcase/a-doorway-in-the-rain.json \
  --output artifacts/a-doorway-in-the-rain-local.docx \
  --asset-manifest examples/showcase/assets/a-doorway-in-the-rain.json \
  --asset-manifest-sha256 332599cca82531c2a272329e818ebc46883c5e14778157a0c2e966dfbfad33d9 \
  --available-font 'Cormorant Garamond' --available-font 'Golos Text' --available-font Literata
zsh tools/word_qa.zsh artifacts/a-doorway-in-the-rain-local.docx .tools/word-doorway
.venv/bin/python -E -s -B tools/word_qa_fonts.py .tools/word-doorway/word.pdf
```

For the [portable edition](../../artifacts/showcase/a-doorway-in-the-rain-portable.docx), repeat with its own output name and omit the three `--available-font` options. Word for Mac 16.115.3 rendered six pages in each edition. The fallback uses Georgia and Calibri and changes line lengths, vertical rhythm and display weight. The current 3 pt opening-heading gap aligns the two native column headings on page 3 in both editions. [Matched Word measurements](../../artifacts/showcase/evidence/review/word-layout-audit.json)

[Primary DOCX](../../artifacts/showcase/a-doorway-in-the-rain.docx) · [Full pages](../../artifacts/showcase/a-doorway-in-the-rain-pages) · [Word and face evidence](../../artifacts/showcase/a-doorway-in-the-rain-word.json)

[Portable full pages](../../artifacts/showcase/a-doorway-in-the-rain-portable-pages) · [Word and substitution evidence](../../artifacts/showcase/a-doorway-in-the-rain-portable-word.json)
