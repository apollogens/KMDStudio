# Saturday Repair Table

The [frozen proposal](saturday-repair-table.source.md) gives a fictional committee the decision, costs and operating conditions for a single pilot. The content is original synthetic text and data.

## Art direction

| Direction | Composition and purpose |
| --- | --- |
| Committee paper | Open with the decision deadline and short request. Set the cost ledger below the scope. Collect operational dates, the repeat criteria and the vote on page two. |
| Workshop invitation | Lead with the event date and activity. Use larger display type and a separated time-and-capacity field. Direct visual emphasis toward residents and booking. |

The committee-paper direction fits the approving reader. Manrope carries all type roles, with a large single-line title, a regular decision paragraph, bold section openings and limited deep green. The native cost ledger uses one decimal edge. A second native table keeps the schedule and owners together.

## Reproduce

From the repository root with Python 3.11+ and [verified Manrope](../../docs/TYPE-LIBRARY.md) visible to a newly opened Word session. Use fresh output names. The CLI runs independent package, content and editability checks before publishing.

```sh
python -E -s -S -B skills/kmdstudio/scripts/generate.py --root "$PWD" \
  --spec examples/showcase/saturday-repair-table.json \
  --output artifacts/saturday-repair-table-local.docx --available-font Manrope
zsh tools/word_qa.zsh artifacts/saturday-repair-table-local.docx .tools/word-repair-table
.venv/bin/python -E -s -B tools/word_qa_fonts.py .tools/word-repair-table/word.pdf
```

Word for Mac 16.115.3 reproduced both original pages with Manrope regular and bold.

[Editable DOCX](../../artifacts/showcase/saturday-repair-table.docx) · [Full pages](../../artifacts/showcase/saturday-repair-table-pages) · [Word and face evidence](../../artifacts/showcase/saturday-repair-table-word.json)
