"""Draw the original synthetic contour illustrations. Uses the pinned raster extra."""

import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SIZE = (1200, 675)
INK = "#14393B"
TEXT = "#284D48"
PAPER = "#E8F0E7"
GRID = "#C7D9CE"
ORANGE = "#B63B24"
FILLS = ["#D8E7D9", "#C0D9C6", "#9FC7AE", "#79AF94"]
DISTANCES = (0, 50, 100, 150, 200, 250, 270, 290, 310, 330, 350)
ELEVATIONS = (115, 120, 130, 140, 150, 155, 150, 140, 130, 120, 115)
FONT_ROOT = Path(".tools/editorial-fonts/raw/golos-text")
OUTPUT = Path(__file__).parent


def font(size, bold=False):
    style = "Bold" if bold else "Regular"
    return ImageFont.truetype(str(FONT_ROOT / f"GolosText-{style}.ttf"), size)


def surface(size, color, step):
    image = Image.new("RGB", size, color)
    draw = ImageDraw.Draw(image)
    for x in range(step, size[0], step):
        draw.line((x, 0, x, size[1]), fill=GRID, width=1)
    for y in range(step, size[1], step):
        draw.line((0, y, size[0], y), fill=GRID, width=1)
    return image, draw


def curve(x_center, y_center, left, right, y_radius, phase):
    coords = []
    for index in range(361):
        angle = math.radians(index)
        c, s = math.cos(angle), math.sin(angle)
        radius = left if c < 0 else right
        x = x_center + radius * c + 16 * s ** 2 * math.sin(3 * angle + phase)
        y = y_center + y_radius * s * (1 + 0.1 * math.sin(3 * angle + phase))
        coords.append((round(x), round(y)))
    return coords


def outline(draw, coords, fill, color, width=3):
    draw.polygon(coords, fill=fill)
    draw.line(coords, fill=color, width=width, joint="curve")


def marker(draw, at, radius, fill, edge=None):
    x, y = at
    draw.ellipse((x - radius, y - radius, x + radius, y + radius),
                 fill=fill, outline=edge, width=2)


def text(draw, at, value, *, size=27, bold=False, fill=INK, anchor="la"):
    draw.text(at, value, fill=fill, font=font(size, bold), anchor=anchor)


def map_figure():
    image, draw = surface(SIZE, PAPER, 48)
    center, baseline = 830, 344
    def x(metres):
        return 130 + round(2.8 * metres)
    for index, (left, right, radius) in enumerate([(50, 330, 224), (100, 310, 179),
                                                  (150, 290, 127), (200, 270, 73)]):
        points = curve(center, baseline, center - x(left), x(right) - center, radius, 0.3)
        outline(draw, points, FILLS[index], TEXT)
        label_x, label_y = points[254]
        heading = str(120 + index * 10)
        draw.rounded_rectangle((label_x - 32, label_y - 15, label_x + 32, label_y + 15),
                               radius=4, fill=FILLS[index])
        text(draw, (label_x, label_y), heading, size=27, bold=True, anchor="mm")
    draw.line((x(0), baseline, x(350), baseline), fill=ORANGE, width=4)
    for distance in DISTANCES:
        marker(draw, (x(distance), baseline), 6, "#FDFCF5", ORANGE)
    text(draw, (x(0) - 25, baseline - 32), "А", size=35, bold=True, fill=ORANGE)
    text(draw, (x(350) + 10, baseline - 32), "Б", size=35, bold=True, fill=ORANGE)
    text(draw, (x(250), baseline + 33), "155", size=22, bold=True, fill=INK, anchor="mm")
    draw.line((130, 596, 410, 596), fill=INK, width=4)
    for tick in (130, 270, 410):
        draw.line((tick, 587, tick, 605), fill=INK, width=3)
    text(draw, (130, 618), "0", size=23, anchor="mt")
    text(draw, (270, 618), "50", size=23, anchor="mt")
    text(draw, (410, 618), "100 м", size=23, anchor="mt")
    return image


def cover_figure():
    width, height = 1200, 800
    image, draw = surface((width, height), PAPER, 48)
    for index, radius in enumerate((460, 374, 290, 203, 121)):
        points = curve(676, 395, radius * 1.15, radius * 0.92, radius * 0.70, 0.6)
        outline(draw, points, [PAPER, *FILLS][index], INK, width=4)
    draw.line((130, 662, 1060, 190), fill=ORANGE, width=6)
    marker(draw, (130, 662), 12, ORANGE)
    marker(draw, (1060, 190), 12, ORANGE)
    marker(draw, (676, 395), 9, INK)
    for x, y in ((82, 82), (1118, 82), (82, 718), (1118, 718)):
        draw.line((x - 18, y, x + 18, y), fill=INK, width=3)
        draw.line((x, y - 18, x, y + 18), fill=INK, width=3)
    return image


def profile_figure():
    image = Image.new("RGB", SIZE, PAPER)
    draw = ImageDraw.Draw(image)
    left, top, width, height = 146, 115, 966, 455
    bottom = top + height

    def x(distance):
        return left + round(width * distance / 350)

    def y(elevation):
        return bottom - round(height * (elevation - 110) / 50)

    for elevation in range(110, 161, 10):
        draw.line((left, y(elevation), left + width, y(elevation)), fill=GRID, width=2)
        text(draw, (left - 16, y(elevation)), str(elevation), size=24, anchor="rm")
    for distance in range(0, 351, 50):
        draw.line((x(distance), top, x(distance), bottom), fill=GRID, width=2)
        text(draw, (x(distance), bottom + 19), str(distance), size=24, anchor="mt")

    coordinates = [(x(distance), y(elevation))
                   for distance, elevation in zip(DISTANCES, ELEVATIONS, strict=True)]
    draw.polygon([(left, bottom), *coordinates, (left + width, bottom)], fill=FILLS[1])
    draw.line((left, top, left, bottom, left + width, bottom), fill=INK, width=3)
    draw.line(coordinates, fill=ORANGE, width=5, joint="curve")
    for point in coordinates:
        marker(draw, point, 6, "#FDFCF5", ORANGE)
    text(draw, (left, 63), "Высота, м", size=26, bold=True)
    text(draw, (left + width, 642), "Расстояние от А, м", size=26, bold=True, anchor="rm")
    text(draw, (x(250) + 12, y(155) - 39), "155 м", size=27, bold=True)
    return image


if __name__ == "__main__":
    for name, image in (("cover", cover_figure()), ("map", map_figure()),
                        ("profile", profile_figure())):
        image.save(OUTPUT / f"contour-{name}.png")
