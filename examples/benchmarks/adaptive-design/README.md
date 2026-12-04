# Adaptive design challenge

The four briefs below predate Document Excellence V. Their source and design inputs are identical across IV and V. The separate exception register is a synthetic width stress case, frozen before work on preflight.

| Reader task | Frozen brief | Word evidence |
| --- | --- | --- |
| Follow the reading sequence and relate the prints to the index. | [The edge of the water](../design-knowledge/edge-of-the-water.json) | Six pages. Art-led opening, captioned and paired plates, prose, a native index and a separate closing prompt. |
| Learn the sliding window and work the calculation. | [Сумма окна](../design-knowledge/rolling-window.json) | Two pages. Native worked sequence, aligned trace data, editable listing, and exercise. |
| Decide which dispatch batches to hold and reconcile totals. | [Dispatch Readiness](../visual-intelligence/dispatch-readiness.json) | Two pages. Two five-column ledgers preserve all 32 rows and labelled counts. |
| Learn to differentiate a route, DNS, HTTP and the available evidence. | [Как работают компьютерные сети](../networking/networking.json) | Nine pages. Russian prose, two-column comparisons, inline images and captions, exact protocol and code listings, native tables and exercises. |

For the first four, the two runs produced identical DOCX bytes and identical 19 Word page images on the same host. The exhibition brief deliberately uses sparse chapter pages. The workbook puts long material in full-width flow and uses columns for local comparisons. The existing sequence, table, caption and paired-figure flows cover these cases. Report bars are separately covered by the retained dispatch showcase and shared-scale checks.

## Focused correction

Run from the repository root with Python 3.11 or newer. Generate fresh artifacts into an existing local directory.

```sh
mkdir -p .tools/adaptive-proof
for name in dispatch-exception dispatch-exception-refined; do
  python -E -s -S -B skills/kmdstudio/scripts/generate.py --root "$PWD" \
    --spec "examples/benchmarks/adaptive-design/$name.json" --preflight
  python -E -s -S -B skills/kmdstudio/scripts/generate.py --root "$PWD" \
    --spec "examples/benchmarks/adaptive-design/$name.json" \
    --output ".tools/adaptive-proof/$name.docx"
  zsh tools/word_qa.zsh ".tools/adaptive-proof/$name.docx" ".tools/adaptive-proof/$name"
done
python -E -s -S -B skills/kmdstudio/scripts/review_quality.py --root "$PWD" \
  --record artifacts/document-excellence-v/correction.json
```

The generated first edition should match the retained IV DOCX exactly. The second matches the V corrected DOCX. Open each through the approved Word read-only QA path. Generation and correction-record verification need no Word installation. [Matched pages and native files](../../../artifacts/document-excellence-v/README.md)
