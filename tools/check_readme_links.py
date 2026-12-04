"""Check literal local links and images in both root READMEs."""

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
READMES = ("README.md", "README.ru.md")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
MARKDOWN_LINK = re.compile(r"\]\(\s*(?:<([^>]+)>|([^\s)]+))")
HTML_LINK = re.compile(r"""\b(?:href|src)\s*=\s*(["'])(.*?)\1""", re.IGNORECASE)
HEADING = re.compile(r"^ {0,3}#{1,6}\s+(.+?)\s*#*\s*$")
HTML_ANCHOR = re.compile(r"""\b(?:id|name)\s*=\s*(["'])(.*?)\1""")


def prose(path):
    fence = None
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        marker = FENCE.match(line)
        if marker:
            token = marker[1]
            if fence is None:
                fence = token
            elif token.startswith(fence) and not line[marker.end():].strip():
                fence = None
            continue
        if fence is None:
            yield number, line


def anchors(path):
    result = set()
    counts = {}
    for _, line in prose(path):
        result.update(anchor for _, anchor in HTML_ANCHOR.findall(line))
        heading = HEADING.match(line)
        if heading:
            slug = re.sub(r"[^\w -]", "", heading[1].lower()).replace(" ", "-")
            index = counts.get(slug, 0)
            result.add(f"{slug}-{index}" if index else slug)
            counts[slug] = index + 1
    return result


def check_readmes(root=ROOT):
    root = root.resolve()
    errors = []
    for name, translation in (READMES, READMES[::-1]):
        readme = root / name
        if not readme.is_file():
            errors.append(f"{name}: file missing")
            continue
        switched = False
        for number, line in prose(readme):
            links = [angle or bare for angle, bare in MARKDOWN_LINK.findall(line)]
            links.extend(link for _, link in HTML_LINK.findall(line))
            for link in links:
                url = urlsplit(link)
                if url.scheme or url.netloc:
                    continue
                relative = unquote(url.path)
                target = (root / relative).resolve() if relative else readme
                fragment = unquote(url.fragment)
                if target == root / translation and number <= 10:
                    switched = True
                if not target.is_relative_to(root) or not target.exists():
                    errors.append(f"{name}:{number}: missing local target {link}")
                elif fragment and target.is_file() and target.suffix == ".md":
                    if fragment not in anchors(target):
                        errors.append(f"{name}:{number}: missing heading or anchor {link}")
        if not switched:
            errors.append(f"{name}: reciprocal language link must appear near the top")
    return errors


if __name__ == "__main__":
    failures = check_readmes()
    if failures:
        sys.exit("\n".join(failures))
    print("Both README language switches and local targets verified.")
