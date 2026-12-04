"""Report bounded geometry, estimated text pressure and Word uncertainties."""

from itertools import islice
from unicodedata import category, east_asian_width

from design import DOCX_FONT_FALLBACKS, EDITORIAL_MODES, font_substitutions
from layout import CODE_INSET_TWIPS, page_text_width, table_column_widths

MAX_FINDINGS = 12


def width_units(text):
    """Approximate full-width characters and ignore combining marks and joiners."""
    return sum(2 if east_asian_width(char) in {"W", "F"} else 1 for char in text
               if category(char) not in {"Mn", "Me", "Cf"})


def table_findings(block, page_width, body_pt, cell_pt):
    widths = table_column_widths(block, page_width)
    rows = (block["headers"], *block["rows"])
    for column, width in enumerate(widths):
        usable = width - 2 * cell_pt * 20
        location = f'{block["id"]} column {column + 1}'
        if usable < 3 * body_pt * 20:
            yield (f"GEOMETRY KMD-PF-101 {location}: {usable / 20:.1f} pt after cell padding, "
                   "less than three body ems. Review column weights and cell padding.")
        longest = max((width_units(word) for row in rows
                       for word in row[column].split()), default=0)
        if longest * body_pt * 11 > usable:
            yield (f"ADVISORY KMD-PF-201 {location}: a long cell token may wrap. "
                   "Give this column more width and verify exact labels in Word.")


def code_findings(block, page_width, code_pt):
    usable = page_width - 2 * CODE_INSET_TWIPS
    lengths = [width_units(line.expandtabs(4)) for line in block["text"].split("\n")]
    longest = max(lengths)
    if longest * code_pt * 12 > usable:
        line = lengths.index(longest) + 1
        yield (f'ADVISORY KMD-PF-202 {block["id"]} line {line}: a long code line may wrap. '
               "Review page margins or code type size and verify in Word with source intact.")


def findings(spec, design, available_fonts):
    typography, spacing = design["typography"], design["spacing"]
    if spec.get("mode") in EDITORIAL_MODES:
        substitutions = font_substitutions(spec["design"], available_fonts, document=True)
        for requested, resolved in sorted(substitutions.items()):
            yield (f"RESOLVED KMD-PF-102 {requested} -> {resolved}: "
                   "verify the fallback edition or declare the face after a renderer check.")
    undeclared = {family for role, family in typography.items()
                  if role.endswith("_font") and family in DOCX_FONT_FALLBACKS
                  and family not in available_fonts}
    for family in sorted(undeclared):
        yield (f"RENDERER KMD-PF-302 {family}: the DOCX retains this undeclared family. "
               "Check the effective face in Word.")
    width = page_text_width(spacing["margin_mm"])
    for block in spec["blocks"]:
        if block["kind"] == "table":
            yield from table_findings(block, width, typography["body_pt"], spacing["cell_pt"])
        elif block["kind"] == "code":
            yield from code_findings(block, width, typography["code_pt"])


def report(spec, design, available_fonts):
    diagnostics = findings(spec, design, available_fonts)
    yield from islice(diagnostics, MAX_FINDINGS)
    if omitted := sum(1 for _ in diagnostics):
        yield f"SUMMARY KMD-PF-401 {omitted} additional findings omitted."
    yield ("RENDERER KMD-PF-301 Line wrapping, effective fonts and pagination "
           "require inspection in the target application.")
