#!/usr/bin/env python3
"""Compose repository previews from complete, retained Word page images."""

import argparse
import re
from pathlib import Path
from xml.etree import ElementTree

from PIL import Image, ImageDraw, ImageFont

INK = "#252341"
PAPER = "#F5F1E8"
LIME = "#D9EC95"
RULE = "#59566C"
MUTED = "#CECAD6"
ROOT = Path(__file__).resolve().parent.parent


def stamp(canvas, mark_path, left, top, size):
    svg = ElementTree.parse(mark_path).getroot()
    draw = ImageDraw.Draw(canvas)
    draw.rectangle((left, top, left + size - 1, top + size - 1), fill=LIME)
    _, _, width, height = (int(value) for value in svg.attrib["viewBox"].split())
    for polygon in svg.findall(".//{http://www.w3.org/2000/svg}polygon"):
        points = [
            (left + int(x) * size / width, top + int(y) * size / height)
            for x, y in (pair.split(",") for pair in polygon.attrib["points"].split())
        ]
        draw.polygon(points, fill=INK)


def load_page(path, height):
    with Image.open(path) as source:
        width = round(source.width * height / source.height)
        return source.convert("RGB").resize((width, height), Image.Resampling.LANCZOS)


def mount(canvas, path, left, top, height):
    page = load_page(path, height)
    draw = ImageDraw.Draw(canvas)
    right, bottom = left + page.width, top + page.height
    draw.rectangle((left + 6, top + 8, right + 5, bottom + 7), fill="#17162A")
    canvas.paste(page, (left, top))
    draw.rectangle((left, top, right - 1, bottom - 1), outline="#D3D0C8")
    return right


def load_fonts(directory):
    return {
        "display": directory / "cormorant-garamond" / "CormorantGaramond-Regular.ttf",
        "italic": directory / "cormorant-garamond" / "CormorantGaramond-Italic.ttf",
        "bold": directory / "manrope" / "manrope-bold.ttf",
        "regular": directory / "manrope" / "manrope-regular.ttf",
    }


def composite(pages, fonts, mark, social=False):
    canvas = Image.new("RGB", (1600, 800), INK)
    draw = ImageDraw.Draw(canvas)
    draw.line((72, 152, 1528, 152), fill=RULE, width=2)
    draw.line((72, 728, 1528, 728), fill=RULE, width=2)
    draw.line((770, 152, 770, 728), fill=RULE, width=2)
    stamp(canvas, mark, 72, 69, 48)
    draw.text(
        (138, 94), "KMDStudio", fill=PAPER, font=ImageFont.truetype(fonts["bold"], 40), anchor="lm"
    )
    draw.line((805, 186, 1528, 186), fill=RULE, width=1)
    draw.line((805, 694, 1528, 694), fill=RULE, width=1)
    draw.polygon(((957, 648), (1451, 188), (1528, 188), (1034, 648)), fill=LIME)
    left = 850
    first_right = mount(canvas, pages[0], left, 217, 412)
    right = first_right + 26
    second_right = mount(canvas, pages[1], right, 252, 412)
    if second_right > 1526:
        raise ValueError("The page pair extends beyond the artwork grid")
    draw.text(
        (1528, 94),
        "PAGES RENDERED IN MICROSOFT WORD",
        fill=MUTED,
        font=ImageFont.truetype(fonts["bold"], 19),
        anchor="rm",
    )

    left_heading = (72, 380)
    draw.text(
        left_heading,
        "Designed to",
        fill=PAPER,
        font=ImageFont.truetype(fonts["display"], 135),
        anchor="ls",
    )
    draw.text(
        (68, 540),
        "be edited.",
        fill=LIME,
        font=ImageFont.truetype(fonts["italic"], 152),
        anchor="ls",
    )
    draw.text(
        (76, 630),
        "Design intelligence for Word documents.",
        fill=MUTED,
        font=ImageFont.truetype(fonts["regular"], 29),
        anchor="ls",
    )
    if social:
        return canvas.resize((1280, 640), Image.Resampling.LANCZOS)
    return canvas


def specimen(first, second):
    canvas = Image.new("RGB", (900, 600), PAPER)
    draw = ImageDraw.Draw(canvas)
    pages = [load_page(path, 528) for path in (first, second)]
    gap = 26
    left = (canvas.width - sum(page.width for page in pages) - gap) // 2
    if left < 16:
        raise ValueError("The page pair extends beyond the specimen mat")
    for page in pages:
        draw.rectangle((left + 2, 39, left + page.width + 1, 566), fill="#DCD8CE")
        canvas.paste(page, (left, 36))
        draw.rectangle((left, 36, left + page.width - 1, 563), outline="#CCC7BD")
        left += page.width + gap
    return canvas


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fonts", type=Path, default=ROOT / ".tools/editorial-fonts/raw")
    parser.add_argument("--output", type=Path, default=ROOT / "artifacts/brand")
    parser.add_argument("--hero", type=Path, metavar=("PAGE", "PAGE"), nargs=2, required=True)
    parser.add_argument("--social", type=Path, metavar=("PAGE", "PAGE"), nargs=2, required=True)
    parser.add_argument(
        "--specimen", metavar=("NAME", "PAGE", "PAGE"), nargs=3, action="append", default=[]
    )
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    fonts = load_fonts(args.fonts)
    mark = ROOT / "artifacts/brand/mark.svg"
    composite(args.hero, fonts, mark).save(
        args.output / "readme-hero.jpg", quality=94, optimize=True, subsampling=0
    )
    composite(args.social, fonts, mark, social=True).save(
        args.output / "github-social.jpg", quality=92, optimize=True, subsampling=0
    )
    for name, first, second in args.specimen:
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
            parser.error("specimen names must be lowercase hyphenated slugs")
        specimen(Path(first), Path(second)).save(
            args.output / f"{name}.jpg", quality=94, optimize=True, subsampling=0
        )


if __name__ == "__main__":
    main()
