"""Prepare the exact development specimen faces outside KMDStudio generation."""

import argparse
import hashlib
import json
import os
import re
import stat
import struct
import subprocess
import urllib.parse
import urllib.request
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
LOCK = ROOT / "tools/editorial_fonts.lock.json"
RAW = ROOT / ".tools/editorial-fonts/raw"
MAX_FONT = 1_500_000
MAX_LICENSE = 16_384
REQUIRED_SFNT_TABLES = {b"OS/2", b"cmap", b"glyf", b"head", b"hhea", b"hmtx", b"loca", b"maxp", b"name", b"post"}


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def download(url, size):
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect())
    with opener.open(url, timeout=20) as response:
        if response.status != 200 or response.geturl() != url:
            raise ValueError(f"unexpected response for {url}")
        return response.read(size + 1)


def checksum(data):
    padding = (-len(data)) % 4
    padded = data + bytes(padding)
    return sum(word for word, in struct.iter_unpack(">I", padded)) & 0xFFFFFFFF


def inspect_static(data):
    if len(data) < 12 or data[:4] != b"\0\1\0\0":
        raise ValueError("expected TrueType sfnt")
    count, = struct.unpack_from(">H", data, 4)
    end_of_directory = 12 + 16 * count
    if not 1 <= count <= 64 or end_of_directory > len(data):
        raise ValueError("invalid sfnt directory")
    tables, intervals = {}, []
    for tag, expected, offset, size in struct.iter_unpack(">4sIII", data[12:end_of_directory]):
        if tag in tables or offset % 4 or offset < end_of_directory or offset + size > len(data):
            raise ValueError(f"invalid table bounds for {tag!r}")
        table = data[offset:offset + size]
        if tag == b"head":
            if len(table) < 54:
                raise ValueError("invalid head table")
            table = table[:8] + bytes(4) + table[12:]
        if checksum(table) != expected:
            raise ValueError(f"table checksum mismatch for {tag!r}")
        intervals.append((offset, offset + size))
        tables[tag] = table
    intervals.sort()
    if any(end > start for (_, end), (start, _) in zip(intervals, intervals[1:])):
        raise ValueError("overlapping sfnt tables")
    if REQUIRED_SFNT_TABLES - tables.keys() or {b"fvar", b"gvar", b"CFF2"} & tables.keys():
        raise ValueError("expected a single static TrueType face")
    if checksum(data) != 0xB1B0AFBA:
        raise ValueError("font checksum mismatch")
    os2 = tables[b"OS/2"]
    if len(os2) < 64:
        raise ValueError("truncated OS/2 table")
    weight, width, embedding = struct.unpack_from(">HHH", os2, 4)
    selection, = struct.unpack_from(">H", os2, 62)
    return {"weight_class": weight, "width_class": width, "fs_type": embedding,
            "fs_selection": selection, "names": english_names(tables[b"name"])}


def english_names(table):
    version, count, storage = struct.unpack_from(">HHH", table)
    directory_end = 6 + 12 * count
    if version not in (0, 1) or not directory_end <= storage <= len(table):
        raise ValueError("invalid name table")
    names = {}
    for platform, encoding, language, key, size, offset in struct.iter_unpack(">HHHHHH", table[6:directory_end]):
        start = storage + offset
        if start + size > len(table):
            raise ValueError("name exceeds table bounds")
        if platform == 3 and encoding in (1, 10) and language == 0x409 and key in (1, 2, 4, 5, 6, 16, 17):
            names[str(key)] = table[start:start + size].decode("utf-16-be")
    if not {"1", "2", "4", "6"} <= names.keys():
        raise ValueError("required English Windows names missing")
    return names


def directory(path, acquire):
    if acquire:
        path.mkdir(mode=0o700, exist_ok=True)
    info = path.lstat()
    if not stat.S_ISDIR(info.st_mode) or info.st_uid != os.geteuid() or info.st_mode & 0o022:
        raise ValueError(f"expected an owner-controlled directory: {path.relative_to(ROOT)}")


def read_local_file(path, size):
    flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK
    with os.fdopen(os.open(path, flags), "rb") as handle:
        info = os.fstat(handle.fileno())
        if (not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or info.st_size != size
                or info.st_uid != os.geteuid() or info.st_mode & 0o022):
            raise ValueError(f"invalid local file: {path.name}")
        return handle.read(size + 1)


def prepare_family(family, record, acquire):
    repo, revision, files = record["repository"], record["revision"], record["files"]
    if not re.fullmatch(r"[\w.-]+/[\w.-]+", repo) or not re.fullmatch(r"[a-f0-9]{40}", revision):
        raise ValueError("invalid source pin")
    if not re.fullmatch(r"[a-z0-9-]+", family) or files[0]["path"] != "OFL.txt":
        raise ValueError("expected a license before font files")
    target = RAW / family
    directory(target, acquire)
    verified = []
    for entry in files:
        source = entry["path"]
        name = PurePosixPath(source).name
        is_license = source == "OFL.txt"
        known_path = is_license or re.fullmatch(r"fonts/ttf/[A-Za-z0-9-]+\.ttf", source)
        size = entry["bytes"]
        if not known_path or not 0 < size <= (MAX_LICENSE if is_license else MAX_FONT):
            raise ValueError(f"invalid source entry: {source}")
        path = target / name
        if path.exists() or path.is_symlink():
            data = read_local_file(path, size)
            new_file = False
        elif acquire:
            url = f"https://raw.githubusercontent.com/{repo}/{revision}/{urllib.parse.quote(source)}"
            data = download(url, size)
            new_file = True
        else:
            raise ValueError(f"missing local file: {name}")
        if len(data) != size or hashlib.sha256(data).hexdigest() != entry["sha256"]:
            raise ValueError(f"digest mismatch: {name}")
        if is_license:
            if b"SIL OPEN FONT LICENSE Version 1.1" not in data:
                raise ValueError(f"unexpected license: {family}")
        else:
            verified.append({"filename": name, **inspect_static(data)})
        if new_file:
            with path.open("xb") as handle:
                handle.write(data)
    return verified


def change_session(action, result):
    probe = RAW.parent / "probe"
    info = probe.lstat()
    if (not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or info.st_uid != os.geteuid()
            or info.st_mode & 0o022):
        raise ValueError("expected the local Core Text helper built from editorial_fonts_probe.swift")
    files = [str(RAW / family / face["filename"]) for family, faces in result.items() for face in faces]
    subprocess.run([str(probe), f"--session-{action}", *files], check=True, timeout=60)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--acquire", action="store_true", help="fetch missing pinned files over direct HTTPS")
    action.add_argument("--session", choices=("register", "unregister"), help="change macOS login-session registration")
    parser.add_argument("--family", action="append", help="act on selected family IDs from the lock")
    args = parser.parse_args()
    try:
        lock = json.loads(LOCK.read_text(encoding="utf-8"))
        families = args.family or list(lock)
        for path in (RAW.parents[1], RAW.parent, RAW):
            directory(path, args.acquire)
        result = {family: prepare_family(family, lock[family], args.acquire) for family in families}
        if args.session:
            change_session(args.session, result)
    except (OSError, ValueError, KeyError, struct.error, subprocess.SubprocessError) as error:
        parser.exit(1, f"font preparation failed: {error}\n")
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
