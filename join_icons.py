"""Append RPG Maker MV/MZ icons to a copy, keeping all existing IDs.

Run python join_icons.py --help for options. Requires Python 3.10+ and Pillow.
"""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import sys
import zipfile

try:
    from PIL import Image
except ImportError:
    sys.exit("Install Pillow with python -m pip install Pillow")


CELL, COLS = 32, 16
WIDTH, MAX_HEIGHT = CELL * COLS, 8192
LIMIT = MAX_HEIGHT // CELL * COLS
MAX_BYTES = 20 * 1024 * 1024


def png(data, label, loose=False):
    with Image.open(io.BytesIO(data), formats=["PNG"]) as image:
        if getattr(image, "is_animated", False):
            raise ValueError(f"{label}: animated PNGs are unsupported")
        if loose:
            if image.size not in ((16, 16), (CELL, CELL)):
                raise ValueError(f"{label}: expected a 16x16 or 32x32 icon")
        elif image.width != WIDTH or image.height % CELL or image.height > MAX_HEIGHT:
            raise ValueError(f"{label}: expected a 512px sheet with rows of 32px, up to {MAX_HEIGHT}px high")
        result = image.convert("RGBA")
    if loose and result.width == 16:
        return result.resize((CELL, CELL), Image.Resampling.NEAREST)
    return result


def read_file(path):
    if not path.is_file() or path.stat().st_size > MAX_BYTES:
        raise ValueError(f"{path.name}: expected a file up to 20 MiB")
    return path.read_bytes()


def entries(source):
    """Yield (name, RGBA, loose). Never extract archives to disk."""
    if source.is_dir():
        paths = sorted((p for p in source.iterdir() if p.suffix.lower() == ".png"),
                       key=lambda p: (p.name.casefold(), p.name))
        if not 1 <= len(paths) <= LIMIT:
            raise ValueError(f"{source.name}: expected 1 to {LIMIT} loose PNGs")
        for p in paths:
            yield p.name, png(read_file(p), p.name, True), True
    elif source.suffix.lower() == ".zip":
        with zipfile.ZipFile(source) as z:
            if len(z.filelist) > 10000:
                raise ValueError(f"{source.name}: too many ZIP members")
            files = [i for i in z.filelist if not i.is_dir() and not i.filename.startswith("__MACOSX/")]
            sheets = [i for i in files if PurePosixPath(i.filename).name.lower() == "iconset.png"]
            if len(sheets) > 1:
                raise ValueError(f"{source.name}: multiple sheets. Pass the desired PNG directly")
            chosen = sheets or sorted(
                (i for i in files if PurePosixPath(i.filename).parent.parts[-2:] == ("sprites", "icons")
                 and i.filename.lower().endswith(".png")),
                key=lambda i: (i.filename.casefold(), i.filename))
            if not chosen:
                raise ValueError(f"{source.name}: need IconSet.png or sprites/icons/*.png. Unpack outer bundles first")
            if (len(chosen) > LIMIT or len({i.filename for i in chosen}) != len(chosen)
                    or sum(i.file_size for i in chosen) > MAX_BYTES):
                raise ValueError(f"{source.name}: duplicate entries or icon data exceeds limits")
            for item in chosen:
                yield item.filename, png(z.read(item), item.filename, not sheets), not sheets
    else:
        yield source.name, png(read_file(source), source.name), False


def cell_xy(index):
    return index % COLS * CELL, index // COLS * CELL


def digest(data):
    return hashlib.sha256(data).hexdigest()


def csv_name(name):
    name = PurePosixPath(name).name
    # Keep file names as text in spreadsheets. JSON retains the original path.
    return name if name[:1].isalnum() or name.startswith("_") else "'" + name


def merge(base, sources):
    canvas = Image.new("RGBA", (WIDTH, MAX_HEIGHT))
    used, original = 0, None
    seen = set()
    if base is not None:
        raw = read_file(base)
        image = png(raw, base.name)
        canvas.paste(image, (0, 0))
        used = image.height // CELL * COLS
        original = dict(name=base.name, sha256=digest(raw), slots=used)
        seen.add(digest(image.tobytes()))
    icons, inputs = [], []
    for source in sources:
        start = len(icons)
        group = hashlib.sha256()
        for name, image, loose in entries(source):
            group.update(image.tobytes())
            if loose:
                used = max(1, used)
                slots = 1
            else:
                used = (used + COLS - 1) // COLS * COLS
                slots = image.height // CELL * COLS
            if used + slots > LIMIT:
                raise ValueError(f"Output exceeds this tool's {MAX_HEIGHT}px height limit")
            canvas.paste(image, cell_xy(used))
            alpha = image.getchannel("A")
            for old in range(slots):
                x, y = cell_xy(old)
                if not alpha.crop((x, y, x + CELL, y + CELL)).getbbox():
                    if loose:
                        raise ValueError(f"{name}: empty icon")
                    continue
                if used + old == 0:
                    raise ValueError(f"{name}: a fresh sheet needs a transparent slot 0")
                icons.append(dict(source=len(inputs) + 1, file=name, old_id=None if loose else old,
                                  new_id=used + old))
            used += slots
        if len(icons) == start:
            raise ValueError(f"{source.name}: no visible icons")
        if group.hexdigest() in seen:
            raise ValueError(f"{source.name}: duplicate image data. Include each source only once")
        seen.add(group.hexdigest())
        inputs.append(dict(name=source.name, count=len(icons)-start))
    height = (used + COLS - 1) // COLS * CELL
    output = io.BytesIO()
    canvas.crop((0, 0, WIDTH, height)).save(output, "PNG")
    data = output.getvalue()
    report = dict(base=original, sources=inputs, width=WIDTH, height=height, sha256=digest(data),
                  count=len(icons), icons=icons)
    return data, report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--base", type=Path, help="existing img/system/IconSet.png (read only)")
    mode.add_argument("--new", action="store_true", help="start empty for a trial or a new game")
    parser.add_argument("sources", nargs="+", type=Path,
                        help="IconSet PNGs, folders of loose PNGs, or individual pack ZIPs, in order")
    target = parser.add_mutually_exclusive_group(required=True)
    target.add_argument("--out", type=Path, help="new folder for IconSet.png, ids.csv and ids.json")
    target.add_argument("--dry-run", action="store_true", help="print the JSON map without writing files")
    args = parser.parse_args()
    try:
        data, report = merge(args.base, args.sources)
        manifest = json.dumps(report, indent=2) + "\n"
        if args.dry_run:
            print(manifest, end="")
            return
        if args.out.exists():
            raise ValueError("Choose a new --out folder. Existing folders are never overwritten")
        args.out.mkdir()
        with (args.out / "IconSet.png").open("xb") as stream:
            stream.write(data)
        with (args.out / "ids.csv").open("x", encoding="utf-8-sig", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=["source", "file", "old_id", "new_id"])
            writer.writeheader()
            writer.writerows(dict(row, file=csv_name(row["file"])) for row in report["icons"])
        with (args.out / "ids.json").open("x", encoding="utf8", newline="\n") as stream:
            stream.write(manifest)
        print(f"Added {report['count']} icons. See IconSet.png, ids.csv and ids.json in the new folder.")
    except (OSError, ValueError, zipfile.BadZipFile, RuntimeError, Image.DecompressionBombError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
