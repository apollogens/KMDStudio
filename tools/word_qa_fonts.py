"""Report the faces used for actual text in a local Word diagnostic export."""

import argparse
import json
import re
from pathlib import Path

from pypdf import PdfReader


def used_faces(path):
    if not 0 < path.stat().st_size <= 32 * 1024 * 1024:
        raise ValueError("expected a bounded Word diagnostic export")
    with path.open("rb") as stream:
        reader = PdfReader(stream)
        if not 1 <= len(reader.pages) <= 100:
            raise ValueError("unexpected page count")
        result = []
        for number, page in enumerate(reader.pages, 1):
            faces = {}

            def collect(value, _cm, _tm, font, _size):
                if font is not None and value.strip():
                    name = re.sub(r"^/?(?:[A-Z]{6}\+)?", "", str(font["/BaseFont"]))
                    faces.setdefault(name, []).append(value.strip())

            page.extract_text(visitor_text=collect)
            result.append({"page": number, "text_by_effective_face": dict(sorted(faces.items()))})
        return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("diagnostic", type=Path)
    args = parser.parse_args()
    print(json.dumps(used_faces(args.diagnostic), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
