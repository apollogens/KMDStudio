# Typography for editable Word documents

Keep structured defaults for a conventional, predictable document. Use this guide for creative and hybrid Word briefs that need a distinct reading experience.

## Make four decisions

1. **Name the reading task.** What must be found first and what must be read carefully? A lecture may need lively headings and quiet body text. A confirmation may need one restrained family and a prominent deadline.
2. **Start with the body.** In A4 try 11–13 pt and inspect the actual font at reading size. Aim for roughly 55–75 characters on full prose lines as a starting point. Adjust `body_line_percent`, `measure_percent` and `spacing.paragraph_pt` together. A Word line percentage uses the font's automatic line metrics. Keep wider space for long code and native tables.
3. **Give each role a purpose.** Choose one family or add a visibly different display or reading face. Reserve condensed or wide display faces for short text and choose one difference readers can see quickly, such as scale, weight or stroke contrast. Put captions close to their subject and use a mono face for exact code.
4. **Verify and correct.** Check regular and requested styled faces, scripts and exact symbols with the authorized host. Generate the DOCX with confirmed families, inspect every Word page and record requested, resolved and effective faces. Adjust one thing at a time when wrapping, spacing or glyphs fail.

| Need | Try this first when the face is verified |
| --- | --- |
| Quiet instructions or booking | Manrope regular and bold for a single family. Check Aptos if unavailable. |
| Body text for mixed Latin and Cyrillic | Golos Text for a clear sans or Literata for a reading serif. |
| Strong short display | Alumni Sans for a narrow title, Cormorant Garamond for a high-contrast serif, or Unbounded for a broad title with room to wrap. Choose one. |
| Source listing | JetBrains Mono, with Consolas as a candidate fallback. Check exact Cyrillic and punctuation. |

See the [pairing studies](typography-pairings.md) for five reproducible role mappings and common mistakes.

## Map to Word

In `design.tokens.typography`, use display for the title, heading and subheading for the outline, lead for opening statements, body for reading and tables, caption and metadata for supporting text, and monospace for code. Use `lead_pt` between body and Heading 1 with its own leading. Cover leads share the lead tokens. A short Literata or Georgia lead supports `lead_style: italic` after verifying the real italic or bold italic. Use `display_tracking_twips` sparingly and read the exact title in Word. Keep tabular comparison in native cells with consistent units and alignment.

Use `regular` or `bold` only where that native face exists. For Manrope display or Heading 1, `semibold` and `extrabold` use the separately named static faces. In those cases declare both `--available-font Manrope` and the verified `--available-font 'Manrope SemiBold'` or `--available-font 'Manrope ExtraBold'` as applicable. A missing named face blocks generation. For a portable edition, change the requested weight to regular or bold and check the layout again. The regular setting selects Arial Black without an added bold toggle.

The optional flags declare operator-verified availability. A family name in the brief, an XML attribute or a font menu is insufficient. For Word, undeclared Manrope and Onest resolve to Aptos, Golos Text to Calibri, Literata and Cormorant Garamond to Georgia, Alumni Sans to Arial Narrow, Unbounded to Verdana, JetBrains Mono to Consolas, and Inter and IBM Plex Sans to Arial. These are role-based fallback candidates with different metrics. Verify the actual host fonts and render all affected pages. Record substitutions and recipient prerequisites. Generation is offline and includes no font binaries.

## Design decisions

| Card and occasion | Decision and supported controls | Avoid | Verify |
| --- | --- | --- | --- |
| D04 Typographic contrast | Lead with the information the reader needs. Use one visible change in family, scale or weight. Keep notes and supporting values distinct from the action. | Treating the largest numerical value as the strongest result, widening long labels with tracking, or assuming synthetic bold. | At actual size, identify the action first. Check script-specific glyphs, long-line measure, title wraps and actual font resources. |
| D14 Constraint-aware fallback | Select the checked fallback, then restore hierarchy by adjusting size, line spacing and measure. Use serial blocks if a width-sensitive region fails. | Embedding unreviewed files or forcing wraps or alignment with spaces. | Check title, tables, code, wrapping, paragraph flow and exact editable text after resolving the fallback. |

Review a new optional family's exact source, license and digest in the authorized development environment. Keep acquisition and activation outside generation. Rendering evidence documents one environment. The recipient still needs the relevant faces or a separately checked alternative.
