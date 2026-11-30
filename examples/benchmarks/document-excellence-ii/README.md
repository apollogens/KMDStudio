# Document Excellence II benchmarks

The retained Document Excellence I candidate briefs are the frozen sources for the Python lecture, cooler-route report, exhibition guide and booking. The new synthetic source and frozen control are [Community radio archive migration](baseline/radio-archive.json). The [comparison criteria](../../../docs/REVIEW-EDITORIAL-CRITERIA.md) record the baseline revision and source requirements. See the [rendered gallery](../../../artifacts/document-excellence-ii).

| Study | Briefs and design decisions |
| --- | --- |
| Typography isolation | [Booking](isolation/reading-room-booking.json) uses linked Manrope styles and a compact confirmation hierarchy. [Exhibition](isolation/edge-of-the-water.json) uses Cormorant Garamond for display and Literata for text and italic leads. Both keep the original artwork, geometry, order, palette and block structure. |
| Integrated editorial | [Python](integrated/python-classes.json) uses Alumni Sans, Golos Text and JetBrains Mono, a more compact illustration frame, padded code and four native writing paragraphs. [Report](integrated/cooler-route.json) uses named Manrope weights and Literata, reduces the supporting 240 and emphasizes the evidence about 18 potential sites. |
| Integrated editorial | [Exhibition](integrated/edge-of-the-water.json) preserves both complete comparison images in equal-width native frames. [Radio archive](integrated/radio-archive.json) uses a short Unbounded display, Golos Text for reading, a strong release lead and measured ledger columns. |
| Portability | [Report](portable/cooler-route.json) uses Aptos and Georgia. Both are checked in the tested Word environment. |
| Native text specimen | [Editorial roles](specimens/editorial-roles.json) exercises distinct named Manrope weights, Literata italic, technical characters, a numeric table and editable JetBrains Mono code. |

## Reproduce

Use physical workspace paths, a fresh output path and the authorized Python. The clean-package command regenerates every brief above, compares the retained DOCX parts and checks frozen sources and previous regression fixtures. Its explicit availability flags reproduce the selected font declarations. Rendering requires the actual faces in Word. [Type Library](../../../docs/TYPE-LIBRARY.md)

```sh
python -E -s -B tools/verify_bundle.py --presentation-artifacts artifacts/presentation
```

The following normal CLI invocation generates the editorial report. Use the matching [previously reviewed manifests](../document-excellence/README.md#reproduce) for the illustrated briefs. Booking, radio and the specimen omit the manifest arguments. The portable report also omits the font flags.

```sh
mkdir -p .tools
python -E -s -S -B skills/kmdstudio/scripts/generate.py \
  --root "$(pwd -P)" \
  --spec examples/benchmarks/document-excellence-ii/integrated/cooler-route.json \
  --output .tools/cooler-route-typography.docx \
  --asset-manifest examples/benchmarks/creative/assets/manifest.json \
  --asset-manifest-sha256 754b9b648552f01659071528a43abffcbdfe775b6b48f6c164fd6fec853fee6f \
  --available-font Manrope --available-font 'Manrope ExtraBold' \
  --available-font 'Manrope SemiBold' --available-font Literata

zsh tools/word_qa.zsh .tools/cooler-route-typography.docx .tools/cooler-route-word-qa
python -E -s -B tools/word_qa_fonts.py .tools/cooler-route-word-qa/word.pdf
```

Run the Word QA helper on already checked local DOCX specimens in the authorized desktop session. It stages a read-only copy, compares the copy with the original after export and captures PNGs and a local diagnostic PDF. The published evidence comprises PNGs and inferred face attribution from diagnostic text spans. Production PDF delivery uses the separate qualified renderer workflow.
