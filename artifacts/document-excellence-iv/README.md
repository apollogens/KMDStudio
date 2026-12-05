# A cooler route · spacing for the action list

Page 4 of the portable report places the action list immediately below the last table rule. The matched candidate keeps the original brief and adds `"space_before": true` to `next-actions`. Its first native list paragraph receives the existing 15 pt `component_pt` interval. The list continues to use native bullet numbering. [Frozen brief](../../examples/benchmarks/document-excellence-ii/portable/cooler-route.json) · [Earlier review](../../docs/VERIFICATION-DOCUMENT-EXCELLENCE-II.md)

| Measure | Control | Candidate |
| --- | ---: | ---: |
| Total pages | 4 | 4 |
| Empty raster rows between the closing table rule and the first visible list ink | 3 | 27 |
| PDFKit text gap from the last table line to the first list line | 12.29 pt | 27.41 pt |
| DOCX SHA-256 | `916b0af03b5530991c2d68eecee755574158ac00f40f73b0fd42e26eb013db34` | `742900c13e5692ab930a3ad8c5e4770b374f490b1a49e386034f6c9880db3d12` |
| Page 4 PNG SHA-256 | `f985386d12a73ae44ff0a18a4809cb56296858455c0978648dad440a97e664c6` | `8269fb0965a21fd461ee4d22db0123883f51f0809f96dfbd942d3bbb8fe0e25b` |

Both packages passed `generate.py` and the candidate passed a separate `check_docx` invocation against its brief. Removing the single direct `w:spacing` element from the candidate's first list item makes `word/document.xml` identical after XML normalization. Every other package part matches byte for byte. The control DOCX and all four control renders match the retained files. Candidate pages 1–3 also match. [Control DOCX](../document-excellence-ii/portable/cooler-route.docx) · [Control page 4](../document-excellence-ii/portable/cooler-route-pages/page-04.png)

![Word render of page 4 of A cooler route. The next-action bullets start below the review table with a visible gap.](cooler-route-list-spacing.png)

## Reproduce the comparison

Run from the repository root with Python 3.11 or later. Word 16.115.3 on macOS ARM64 rendered the portable editions with their Aptos and Georgia typography. The local QA helper creates diagnostic PDF intermediates and PNGs at 1.6 pixels per point. Compare page 4 at the same scale. The table rule sits at raster row 699 in both 953 × 1348 PNGs, with first list ink at row 703 and 727 respectively.

```sh
mkdir -p .tools
comparison=$(mktemp -d .tools/list-spacing.XXXXXX)
source=examples/benchmarks/document-excellence-ii/portable/cooler-route.json
python -E -s -S -B - "$source" "$comparison/candidate.json" <<'PY'
import json
import sys
from pathlib import Path

source, target = map(Path, sys.argv[1:])
brief = json.loads(source.read_text(encoding="utf-8"))
next(block for block in brief["blocks"] if block["id"] == "next-actions")["space_before"] = True
target.write_text(json.dumps(brief, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
PY

generate() {
  python -E -s -S -B skills/kmdstudio/scripts/generate.py \
    --root "$(pwd -P)" --spec "$1" --output "$2" \
    --asset-manifest examples/benchmarks/creative/assets/manifest.json \
    --asset-manifest-sha256 754b9b648552f01659071528a43abffcbdfe775b6b48f6c164fd6fec853fee6f
}
generate "$source" "$comparison/control.docx"
generate "$comparison/candidate.json" "$comparison/candidate.docx"
zsh tools/word_qa.zsh "$comparison/control.docx" "$comparison/control"
zsh tools/word_qa.zsh "$comparison/candidate.docx" "$comparison/candidate"
```
