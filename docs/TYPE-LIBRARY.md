# KMDStudio Type Library

Seven families and 21 static TrueType faces were qualified in Microsoft Word for macOS 16.115.2 on Apple Silicon. Qualification covers the exact files in the [development lock](../tools/editorial_fonts.lock.json), the style combinations below, and the sampled text. The [native Word specimen](../artifacts/document-excellence-ii/specimens/native-faces.docx), [full-page renders](../artifacts/document-excellence-ii/specimens/native-faces-pages/) and [text by effective face](../artifacts/document-excellence-ii/specimens/native-faces-effective.json) record the result. The files require the matching faces in the recipient's environment.

## Choose by reading task

| Family ID | Classification and suitable roles | Where to stop | First companion or fallback |
| --- | --- | --- | --- |
| `manrope` | Manrope is a wide-open geometric sans for crisp displays, headings and metadata. At the four tested weights, changes in stroke make distinct hierarchy steps without changing family. | Avoid using the heaviest weight on long headings or dense data. | Pair with Literata for reading or Cormorant Garamond for display-led work. Arial is close in sample width. Aptos covers the sampled technical symbols. |
| `golos-text` | Golos Text is a low-contrast text sans with substantial Cyrillic forms. Use for Russian prose, captions and evidence tables. | Give primary decisions contrast through size and placement as well as weight. | Pair with a condensed Alumni Sans heading or a short Unbounded cover. Aptos is a symbol-complete fallback on the tested Word host. |
| `unbounded` | Unbounded is a very wide geometric display sans. Use for a short title or one metric. | Avoid body text and dense tables. Allow additional title height when the headline is long. | Golos Text supplies a quieter reading texture. Arial Black has a similarly substantial display texture and smaller measured width. Choose its regular face, or test a bold Aptos heading at a different size. |
| `cormorant-garamond` | Cormorant Garamond is an old-style display serif with low x-height, fine contrast and a drawn italic. Use for narrative titles, quotations and catalogue statements. | Use another face for small captions, continuous prose or numeric tables. | Pair with Manrope for labels and body. Times New Roman has a closer measured width than Georgia. Check the substituted heading's new line breaks and weight. |
| `literata` | Literata is a book-text serif with a distinct italic and substantial uppercase forms. Use for continuous reading, lead text and editorial quotations. | Use sans for fine metadata and monospaced text for exact code. | Pair with Manrope or Golos Text for short labels. Georgia is a prose alternative with a comparable x-height. Its glyph repertoire differs. |
| `alumni-sans` | Alumni Sans is a sharply condensed sans for large headlines and compact editorial labels. Its narrow forms free space next to visuals. | Avoid small captions, long paragraphs and comparing numbers at text sizes. | Pair with Golos Text so the reading and display roles use different widths. Arial Narrow and Aptos Narrow are substantially wider. Shorten the measure or allow more lines according to the actual fallback render. |
| `jetbrains-mono` | JetBrains Mono is fixed-width, with visible differentiation of common code characters. Use for exact editable code in technical and hybrid work. | Keep long text in a proportional face. Check wrapping of exact code rather than altering source lines. | Pair with Golos Text or Literata. Consolas and Menlo are alternate fixed-width faces. Consolas yields a shorter line on this host. |

These are role-based choices. Begin with one family, then add a contrasting role only when it helps navigation, reading or a technical task. Use the same choices on repeated page roles. Review headings, body measure, table cells and code after any substitution.

## Resolved faces and style linking

All sample faces supplied all 52 basic Latin letters, 66 Russian Cyrillic letters including Ё and ё, and the sampled digits, punctuation, currency, math and code symbols. The set includes ₽, €, $, £, −, ±, ×, ÷, ≤, ≥, ≈, four arrows, №, decimal point and comma. Sampled coverage is a preflight for the tested reading tasks. Extended Cyrillic languages and specialist symbols require a check against the actual text.

| Library ID | Family and PostScript names in Word's rendered text | Static weight and style |
| --- | --- | --- |
| `manrope` | Manrope. `Manrope-Regular`, `Manrope-Bold`. | Regular 400, linked Bold 700. |
| `manrope` | Manrope SemiBold and Manrope ExtraBold. `Manrope-SemiBold`, `Manrope-ExtraBold`. | Separate native family names with regular style for the real 600 and 800 faces. Their typographic grouping is Manrope, with SemiBold and ExtraBold as typographic subfamily. |
| `golos-text` | Golos Text. `GolosText-Regular`, `GolosText-Bold`. | Regular 400, linked Bold 700. |
| `unbounded` | Unbounded. `Unbounded-Regular`, `Unbounded-Bold`. | Regular 400, linked Bold 700. |
| `cormorant-garamond` | Cormorant Garamond. `CormorantGaramond-Regular`, `CormorantGaramond-Bold`, `CormorantGaramond-Italic`. | Regular 400, linked Bold 700, linked Italic 400. |
| `literata` | Literata. `Literata-Regular`, `Literata-Bold`, `Literata-Italic`, `Literata-BoldItalic`. | Regular and Italic 400, Bold and Bold Italic 700. |
| `alumni-sans` | Alumni Sans. `AlumniSans-Regular`, `AlumniSans-Bold`, `AlumniSans-Italic`. | Regular 400, linked Bold 700, linked Italic 400. |
| `jetbrains-mono` | JetBrains Mono. `JetBrainsMono-Regular`, `JetBrainsMono-Bold`, `JetBrainsMono-Italic`. | Regular and Italic 400. The source has a separate style-linked Bold file with weight class 558. Word used that file when Bold was set. |

For the ordinary linked styles, the full face name is the family plus the style label. The specimen sets the base family in `w:rFonts` and uses native Word bold/italic properties for linked styles. For Manrope SemiBold and ExtraBold the internal family and full face names are exactly as written above, both with regular legacy subfamily and no Word bold flag. The [offline probe](../tools/editorial_fonts.py) records actual name IDs 1, 2, 4, 5, 6, 16 and 17 where present, alongside weight and style-link flags. The native specimen demonstrates underlying Word behavior beyond the typography fields currently exposed by the brief. [OpenType name table](https://learn.microsoft.com/en-us/typography/opentype/spec/name), [OpenType OS/2 table](https://learn.microsoft.com/en-us/typography/opentype/spec/os2), [WordprocessingML RunFonts](https://learn.microsoft.com/en-us/dotnet/api/documentformat.openxml.wordprocessing.runfonts)

The pre-activation Core Text family inventory had none of the seven. Session registration made all seven available to a fresh Core Text process. A Word process that was already running substituted Cambria throughout the probe. After a Word restart, the extracted Latin, Cyrillic, currency and technical samples all used their requested PostScript faces. The diagnostic includes only fonts attributed to actual text spans. An unused Calibri font resource was also present in the PDF. All 70 native paragraphs matched the extracted characters by page and effective face after whitespace normalization. At page scale, Unbounded and Alumni Sans gave the largest differences in line width. Cormorant's fine strokes lost prominence at the same small point size as the sans text. Keep those three mainly in display roles.

## Measured fallback differences

Core Text shaped `Ёлки, объём и точность измерений` with each regular face. Width and x-height are in em. These are sample estimates from the tested macOS/Word fonts. The line can wrap differently in Word with a different font version, text or page measure.

| Sample face | Width / x-height | Alternative on the tested host | Width / x-height |
| --- | --- | --- | --- |
| Manrope | 16.49 / 0.540 | Arial | 16.29 / 0.519 |
| Golos Text | 17.27 / 0.530 | Aptos | 15.76 / 0.476 |
| Unbounded | 21.46 / 0.566 | Arial Black | 20.15 / 0.524 |
| Cormorant Garamond | 13.88 / 0.386 | Times New Roman | 14.83 / 0.447 |
| Literata | 17.76 / 0.507 | Georgia | 16.43 / 0.481 |
| Alumni Sans | 10.78 / 0.495 | Arial Narrow / Aptos Narrow | 13.41 / 0.524 or 14.48 / 0.496 |
| JetBrains Mono | 19.20 / 0.550 | Consolas | 17.59 / 0.490 |

The tested regional symbol differences matter in captions and tables. Aptos covered all the sampled symbols. Arial, Arial Black, Arial Narrow, Times New Roman and Consolas missed the rouble sign in the inspected files. Georgia missed the rouble and four arrows. Use the target application's actual face for the fallback or localize a brief's font choices explicitly and proof the resulting pagination.

## Sources, validation and license

| Family | Official pinned source | OFL attribution |
| --- | --- | --- |
| Manrope | [googlefonts/manrope at 6f81ebe](https://github.com/googlefonts/manrope/tree/6f81ebecdf65e4463b798cc07b16a4f8d5216917) | The Manrope Project Authors |
| Golos Text | [googlefonts/golos-text at 58e7cb1](https://github.com/googlefonts/golos-text/tree/58e7cb1b36693c4d017c33c2c52dc60027449053) | The Golos Text Project Authors |
| Unbounded | [googlefonts/unbounded at f3ec432](https://github.com/googlefonts/unbounded/tree/f3ec43228a864a72487e41552e2140efab9884ea) | The Unbounded Project Authors |
| Cormorant Garamond | [CatharsisFonts/Cormorant at 0167848](https://github.com/CatharsisFonts/Cormorant/tree/016784836d2ad47bc4c62b7f504a0a5875d85aeb) | The Cormorant Project Authors |
| Literata | [googlefonts/literata at 0c2761b](https://github.com/googlefonts/literata/tree/0c2761b727a1b3a7cffd313c37f0f5163dfc7a63) | The Literata Project Authors |
| Alumni Sans | [googlefonts/alumni at 44a7998](https://github.com/googlefonts/alumni/tree/44a7998fa2bfa1b3e119983cdc565dd7f0f03bda) | The Alumni Sans Project Authors |
| JetBrains Mono | [JetBrains/JetBrainsMono at 1937130](https://github.com/JetBrains/JetBrainsMono/tree/19371302b95d218af43299bce79ddbddd0bc364d) | The JetBrains Mono Project Authors |

The lock records every original filename, revision, byte length and exact SHA-256, including the matching OFL 1.1 notices. Acquisition checked the license first and matched each response to the Git tree blob identity. The preparation helper accepts only pinned static TTF files over direct HTTPS without redirects. It verifies identity, TrueType table bounds and checksums, required metadata and absence of variable-outline tables before publishing local copies. The separate Core Text preflight denied writes and network access, restricted home data reads and verified file identity, names, metrics and glyph repertoire. This is scoped development evidence. The TTFs total 6,929,944 bytes and the license texts total 30,828 bytes. They remain in an ignored development directory. The skill bundle carries no font binaries or additional runtime dependency.

All sampled faces reported `fsType = 0` and ship under OFL 1.1. Preserve copyright and license notices when distributing the actual fonts, and review the Reserved Font Names rules before distributing modified versions. The DOCX references faces by name. An Office installation without those files can substitute them and alter wrapping. The separate native specimen diagnostic is an editable DOCX with direct native run properties. Font embedding stays outside the generator and independently checked package profile. [SIL OFL FAQ](https://openfontlicense.org/ofl-faq/), [Microsoft font FAQ](https://learn.microsoft.com/en-us/typography/fonts/font-faq)

Onest remains a research candidate. The previously researched upstream commit provides source and a license, and the sampled official Google Fonts distribution is variable. Golos Text already covers the selected body-sans role using a static tested pair. IBM Plex Sans, Inter, Geologica, Bitter, Lora, Rubik and Prata remain unqualified in this review. Except where their features solve a concrete new need, test the seven selected families first.

## Reproduce on macOS

Run from the repository root with the project Python and trusted Apple developer tools. The first command fetches only missing pinned files. The second reproduces the offline metadata check. `--family` takes any ID above and can be repeated to prepare a smaller set. Keep the original files and notices together at their locked paths.

```sh
.venv/bin/python -E -s -B tools/editorial_fonts.py --acquire
.venv/bin/python -E -s -B tools/editorial_fonts.py > .tools/editorial-fonts/metadata.json
swiftc -module-cache-path .tools/editorial-fonts/swift-cache \
  tools/editorial_fonts_probe.swift -o .tools/editorial-fonts/probe
.tools/editorial-fonts/probe --inventory

font_work="$PWD/.tools/editorial-fonts"
(
  ulimit -t 10
  /usr/bin/sandbox-exec -p '(version 1)(allow default)(deny network*)(deny file-write*)(deny file-read-data (require-all (subpath "/Users") (require-not (subpath (param "FONT_WORK")))))' \
    -D "FONT_WORK=$font_work" "$font_work/probe" "$font_work"/raw/*/*.ttf
) > "$font_work/core-text.json"
```

Review the probe output and obtain any required host approval before activation. To make the files available to Word without copying them into a system or user font directory, register them temporarily in the current login session. Close Word after saving open documents, then reopen it after registration. The renderer has a font cache and the ordering matters. [Apple Core Text registration scopes](https://developer.apple.com/documentation/coretext/ctfontmanagerscope)

```sh
.venv/bin/python -E -s -B tools/editorial_fonts.py --session register
.tools/editorial-fonts/probe --inventory
zsh tools/word_qa.zsh artifacts/document-excellence-ii/specimens/native-faces.docx \
  .tools/editorial-fonts/specimen-rerender
```

The retained specimen has seven pages in family order Manrope, Golos Text, Literata, JetBrains Mono, Unbounded, Cormorant Garamond and Alumni Sans. Each face has the display line `Ёлки и объём`, a mixed Latin, numeric and symbol line, and the same original Russian sentence to expose changes in measure. Match a fresh diagnostic PDF's fonts attributed to these text spans against the published effective-face record. The export is a local Word QA step.

Session registration is scoped to the current macOS login. To remove only the locked session registrations explicitly, close Word and run `.venv/bin/python -E -s -B tools/editorial_fonts.py --session unregister` before moving or deleting any prepared files. If the session method is unavailable on an approved host, use Font Book to validate and install the exact verified files for the current user when permitted, restart Word, then repeat the renderer check. On another operating system, follow its user-level font installation process for the matching faces and repeat specimen rendering. Windows and Writer behavior remain unverified for this collection. [Apple Font Book installation and validation](https://support.apple.com/guide/font-book/install-and-validate-fonts-fntbk1000/mac)

## Repeat check for Document Excellence III

On macOS 26.6.1, the baseline Core Text inventory had none of the seven families. The existing pinned preparation and temporary session registration enabled all seven. A fresh Word 16.115.2 process rendered the seven-page specimen. The sequence of text spans and effective PostScript faces matched the retained record on all pages, including Latin, Cyrillic, the sampled symbols and the actual linked and individually named weights. The exact specimen and original pinned source notices remain unchanged. [Retained instrument and effective faces](../artifacts/document-excellence-ii/specimens)

From the authorized comparison session, export the diagnostic, then compare the actual name and text spans with the retained record:

```sh
python -E -s -B tools/word_qa_fonts.py .tools/editorial-fonts/specimen-rerender/word.pdf \
  > .tools/editorial-fonts/specimen-rerender/effective.json
python -E -s -B - <<'PY'
import json
from pathlib import Path

actual = json.loads(Path(".tools/editorial-fonts/specimen-rerender/effective.json").read_text())
reference = json.loads(Path(
    "artifacts/document-excellence-ii/specimens/native-faces-effective.json"
).read_text())["pages"]
for observed, expected in zip(actual, reference, strict=True):
    assert observed["page"] == expected["page"]
    assert observed["text_by_effective_face"] == expected["text_by_effective_face"], observed["page"]
print("All specimen pages match their retained text and faces.")
PY
```

The Doorway [portable edition](../artifacts/showcase/a-doorway-in-the-rain-portable.docx) is a separate six-page render using the existing engine fallback declarations. Its actual body and display faces are Calibri and Georgia. It preserves all source text and editable content with different wraps. [Portable Word receipt](../artifacts/showcase/a-doorway-in-the-rain-portable-word.json) · [Full pages](../artifacts/showcase/a-doorway-in-the-rain-portable-pages)

Separate recipient-machine editing, saving, reopening and font embedding were NOT RUN. Font binaries remain outside the skill and the existing DOCX profile. An embedding trial requires an isolated receiving environment with the experimental typefaces absent and fresh review of its package parts and relationships.

## Acceptance audit font states

| State | Scope and evidence |
| --- | --- |
| Temporary login-session registration | PASS on the audit Mac. The pinned files were registered with `tools/editorial_fonts.py --session register` before launching Word. The primary Word 16.115.3 exports used the same named faces recorded in the earlier receipts. Unregistration restored the initial inventory. [Core Text registration scopes](https://developer.apple.com/documentation/coretext/ctfontmanagerscope) |
| Persistent installation | NOT RUN. Font Book's Current User installation persists under `~/Library/Fonts`. It is a separate operator action, with scope chosen in Font Book and the pinned files validated before installation. [Apple Font Book settings](https://support.apple.com/en-ie/guide/font-book/fntbk1004/mac) |
| Configured fallback | PASS on the audit Mac. The portable brief was generated with no optional face declarations. After unregistering all seven families, a fresh Word process rendered the same six pages byte-for-byte, using Georgia and Calibri. This is a package variant generated with explicit fallback family names. [Word evidence](../artifacts/showcase/evidence/review/word-layout-audit.json) |
| Recipient portability | NOT RUN. A separate recipient machine must check actual faces, reflow, required glyphs, editing, saving, reopening and accessibility with its own Office font inventory. The current packages do not embed fonts. |

The bundle check verifies declared names and retained evidence files without Word or installed typefaces. The actual text-face observations are from the named Word host.
