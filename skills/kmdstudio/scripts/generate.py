"""Build and verify an editable DOCX or PPTX from a bounded JSON brief."""

import argparse
import sys
import xml.etree.ElementTree as ET
from zipfile import BadZipFile

from design import DOCX_AVAILABLE_FONTS, EDITORIAL_MODES, FONT_FALLBACKS, font_substitutions
from guard import confined, publish_new, read_json, verified_assets, workspace
from layout import WordLayout
from raster import verified_rasters
from review_docx import check_docx
from spec import validate_spec


def build_document(brief, *, illustrations=None, available_fonts=()):
    assets = verified_assets()
    if illustrations:
        assets.update(illustrations)
    spec = read_json(brief)
    design = validate_spec(spec, assets, available_fonts)
    result = WordLayout(spec, assets, design).build()
    check_docx(result, assets, spec=spec, available_fonts=available_fonts)
    return spec, result


def build_presentation(brief, *, illustrations=None, available_fonts=()):
    from pptx import build_pptx
    from presentation_spec import validate_presentation
    from review_pptx import check_pptx

    assets = verified_assets()
    if illustrations:
        assets.update(illustrations)
    spec = read_json(brief)
    design = validate_presentation(spec, assets, available_fonts)
    result = build_pptx(spec, assets, design)
    check_pptx(result, spec, assets, design)
    return spec, result


def parser(description):
    args = argparse.ArgumentParser(description=description)
    args.add_argument("--root", required=True, help="absolute, approved local workspace")
    args.add_argument("--spec", required=True, help="relative UTF-8 JSON brief")
    args.add_argument("--output", required=True, help="new relative output file")
    args.add_argument("--asset-manifest", help="relative reviewed illustration manifest")
    args.add_argument("--asset-manifest-sha256", help="trusted SHA-256 of that manifest")
    args.add_argument("--available-font", action="append", default=[],
                      choices=sorted(DOCX_AVAILABLE_FONTS),
                      help="declare a renderer-verified family or exact named weight")
    return args


def cli_paths(args, suffix):
    root = workspace(args.root)
    if (args.asset_manifest is None) != (args.asset_manifest_sha256 is None):
        raise ValueError("both illustration manifest options are required together")
    brief = confined(root, args.spec, ".json")
    output = confined(root, args.output, suffix, new=True)
    illustrations = (None if args.asset_manifest is None else
                     verified_rasters(root, args.asset_manifest, args.asset_manifest_sha256))
    return brief, output, illustrations


def main():
    cli = parser(__doc__)
    cli.add_argument("--format", choices=("docx", "pptx"),
                     help="output format (defaults to PPTX for a .pptx output, otherwise DOCX)")
    args = cli.parse_args()
    kind = args.format or ("pptx" if args.output.lower().endswith(".pptx") else "docx")
    try:
        if kind == "pptx" and set(args.available_font) - FONT_FALLBACKS.keys():
            raise ValueError("the optional font is supported for DOCX only")
        brief, output, illustrations = cli_paths(args, "." + kind)
        build = build_presentation if kind == "pptx" else build_document
        spec, document = build(brief, illustrations=illustrations,
                               available_fonts=args.available_font)
        if kind == "docx" and "docx" not in spec["formats"]:
            raise ValueError("the brief does not request DOCX")
        publish_new(output, document)
    except (ValueError, OSError, ET.ParseError, BadZipFile) as exc:
        print(f"BLOCKED: {exc}", file=sys.stderr)
        return 2
    print(f"PASS: {kind.upper()} structure and editable content verified. Visual review is separate.")
    if kind == "pptx" or spec.get("mode") in EDITORIAL_MODES:
        substitutions = font_substitutions(spec["design"], args.available_font, document=kind == "docx")
        for requested, fallback in substitutions.items():
            print(f"FONT: {requested} -> {fallback}")
    if kind == "docx" and "pdf" in spec["formats"]:
        print("PDF export uses the separate render_pdf.py command.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
