# Word type pairings

Use a fragment inside `design.tokens.typography` in a creative or hybrid DOCX brief. Adapt size and measure to the text and available faces. Inspect a full page after any substitution. The named study and page identify the retained Word evidence in the Document Excellence II gallery.

## Quiet transactional reading

Manrope regular has enough character for the title and enough texture for details. Keep the deadline in bold at Heading 1 scale. Set date and reference labels at 10 pt and the body at 12 pt with moderate leading. The one-page *Reading room booking* study keeps both dates and the amount in view. Try Aptos in the same roles when Manrope is unavailable. Check line widths again. A display serif added solely to make the booking look designed would create an unnecessary hierarchy.

```json
{
  "display_font": "Manrope", "display_pt": 35, "display_weight": "regular",
  "heading_font": "Manrope", "heading_pt": 23, "heading_weight": "bold",
  "body_font": "Manrope", "body_pt": 12, "body_line_percent": 127,
  "metadata_font": "Manrope", "metadata_pt": 10
}
```

## Decision in an analytical report

Manrope's broad, low-contrast strokes make a clear display and outline. Literata gives the reading paragraphs and table entries a different texture. Use the real Manrope ExtraBold title and SemiBold Heading 1 only with both named faces declared. A bold 17 pt Manrope lead remains stronger than the small count it qualifies. See P1 and P4 of *A cooler route* and P1 of *Чтение и точность в документе*. For the fallback, request ordinary bold with Aptos and Georgia. Avoid using the display weight for every number.

```json
{
  "display_font": "Manrope", "display_pt": 49, "display_weight": "extrabold",
  "heading_font": "Manrope", "heading_pt": 28, "heading_weight": "semibold",
  "lead_font": "Manrope", "lead_pt": 17, "lead_weight": "bold",
  "lead_line_percent": 121,
  "body_font": "Literata", "body_pt": 12, "body_line_percent": 127,
  "caption_font": "Manrope", "caption_pt": 10
}
```

## Quiet exhibition and detailed looking

Use Cormorant Garamond regular at exhibit-title scale and bold for the outline. Its thin strokes need enough size. Literata maintains a readable text color at 12 pt and gives the opening an actual italic with a distinct rhythm. See P1–3 of *The edge of the water*. Try Georgia for display and reading if the optional faces are unavailable. Verify the title wraps and italic color. Avoid the high-contrast display face for small captions.

```json
{
  "display_font": "Cormorant Garamond", "display_pt": 54, "display_weight": "regular",
  "heading_font": "Cormorant Garamond", "heading_pt": 34, "heading_weight": "bold",
  "body_font": "Literata", "body_pt": 12, "body_line_percent": 130,
  "lead_font": "Literata", "lead_pt": 13, "lead_style": "italic",
  "caption_font": "Literata", "caption_pt": 10
}
```

## Lively instruction with exact code

Use Alumni Sans bold for a narrow, emphatic opening and obvious section changes. Golos Text regular holds the Russian running text and bold subheads signal closer reading. JetBrains Mono regular preserves indentation and makes literal punctuation distinct. See P1, P3 and P5 of *Классы и объекты в Python*. Try Arial Narrow, Calibri and Consolas for the same roles. Recheck the list, exact listing and native practice lines. Avoid shrinking the caption below comfortable reading size or making all technical text monospace.

```json
{
  "display_font": "Alumni Sans", "display_pt": 54, "display_weight": "bold",
  "heading_font": "Alumni Sans", "heading_pt": 34,
  "subheading_font": "Golos Text", "subheading_pt": 17,
  "body_font": "Golos Text", "body_pt": 12, "body_line_percent": 129,
  "monospace_font": "JetBrains Mono", "code_pt": 11, "code_line_percent": 121
}
```

## Wide title with practical supporting text

Unbounded regular can give the opening of a utilitarian document a deliberate voice. Give it enough width and let the natural phrase break define a two-line opening. Golos Text regular and bold keep headings, data and instructions in a common family afterward. See P1 and P2 of *Community radio archive migration*. Consider Verdana and Calibri as fallback candidates, with a fresh title-wrap and column-width check. Avoid broad display lettering across a full paragraph.

```json
{
  "display_font": "Unbounded", "display_pt": 38, "display_weight": "regular",
  "heading_font": "Golos Text", "heading_pt": 28,
  "lead_font": "Golos Text", "lead_pt": 14, "lead_weight": "bold",
  "body_font": "Golos Text", "body_pt": 12, "body_line_percent": 125
}
```

## Recognize a weak decision

| Weak combination with original sample text | What to change |
| --- | --- |
| Unbounded for “Low light readings” and Cormorant Garamond for “Shelf observations” at competing title scales | Choose the stronger title voice and let the subheading inherit the reading face. |
| “Walk from the window to the last cabinet before recording the result” in wide display lettering | Test regular body text at the same measure. Reflow the paragraph before sizing the title. |
| “Review the receipts” and its 12 pt body set at nearly the same size and weight | Add space above and tighten space below the heading, then raise its size or weight. |
| “Record number and time of observation” with wide tracking | Leave running text untracked. Reserve small tracking adjustments for short checked titles and labels. |
| A request for 600 weight on a family with no supported 600 mapping | Select a verified linked bold or a qualified named face. An arbitrary weight value cannot express the desired Word font. |
| “Reading made at the west window” as a 7 pt caption | Give the image and caption a wider region and use a tested 10–11 pt caption. |
| “At the late shift” in a new type family only on the final page | Keep the same role assignments and vary the page's grouping, measure or image scale. |
