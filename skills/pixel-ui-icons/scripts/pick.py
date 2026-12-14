"""Find and export studio inventory icons offline. Python 3.10+, standard library."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import re
import sys
import zipfile

ASSETS = Path(__file__).resolve().parents[1] / "assets"
CATALOG = json.loads((ASSETS / "catalog.json").read_bytes())
THEMES = CATALOG["themes"]


def digest(data):
    return hashlib.sha256(data).hexdigest()


def owned_archives(paths):
    """Identify original editions by bytes, never by the names of user files."""
    singles = {pack["archive_sha256"]: key for key, pack in THEMES.items()}
    bundles = {row["sha256"]: row for row in CATALOG["bundle_files"]}
    allowed = {row["archive_bytes"] for row in THEMES.values()} | {v["bytes"] for v in bundles.values()}
    sources = {}
    for path in paths:
        if not path.is_file() or path.stat().st_size not in allowed:
            raise ValueError("Unrecognized archive. Use an original pack, bundle or bundle part.")
        data = path.read_bytes()
        sha = digest(data)
        if sha in singles:
            sources[singles[sha]] = data
        elif sha in bundles:
            with zipfile.ZipFile(io.BytesIO(data)) as archive:
                for theme, member in bundles[sha]["nested"].items():
                    part = archive.read(member)
                    if digest(part) != THEMES[theme]["archive_sha256"]:
                        raise ValueError("Unexpected nested pack.")
                    sources[theme] = part
        else:
            raise ValueError("Archive mismatch. Check the original download and edition.")
    return sources


def normalize(label):
    name = label.strip().lower().removesuffix(".png")
    return re.sub(r"[\s-]+", "_", name)


def option(key, stem, owned):
    pack = THEMES[key]
    free = pack["free"].get(stem)
    data = {"key": key + "/" + stem}
    if free:
        data.update(source="free", pixels=free["px"], sheet_id=free["sheet_id"])
    elif key in owned:
        data.update(source="owned", pixels=pack["pack"][stem])
    else:
        data.update(source="separate", pixels=pack["pack"][stem])
    return data


def candidates(term, theme, owned, show_packs):
    label = normalize(term)
    if "/" in label:
        group, label = label.split("/", 1)
        if group not in THEMES or (theme and group != theme):
            return [], []
        theme = group
    by_id = re.fullmatch(r"#?([1-9][0-9]{0,2})", label)
    available, separate = [], []
    for key, pack in THEMES.items():
        if theme and key != theme:
            continue
        for stem in pack["pack"]:
            item = option(key, stem, owned)
            if by_id:
                if item.get("sheet_id") != int(by_id.group(1)):
                    continue
            elif label != stem:
                continue
            if item["source"] != "separate":
                available.append(item)
            elif show_packs:
                item["store"] = pack["url"] + "?utm_source=github&utm_medium=skill&utm_campaign=pixel_ui_icons"
                item["bundle_only"] = key == "korea"
                separate.append(item)
    return available, separate


def resolve(term, args, owned):
    available, separate = candidates(term, args.theme, owned, args.show_packs)
    result = {"requested":term}
    if len(available) == 1:
        result.update(status="ready", **available[0])
    elif available:
        result.update(status="choose", options=available)
    else:
        result["status"] = "separate" if separate else "missing"
        if not args.show_packs:
            result["scope"] = "free and supplied archives" if owned else "free only"
    if separate:
        result["other_editions"] = separate
    return result


def read_selected(item, owned):
    group, stem = item["key"].split("/")
    pack = THEMES[group]
    if item["source"] == "free":
        base = ASSETS / "free" / group
        image = (base / (stem + ".png")).read_bytes()
        terms = (base / "LICENSE-SAMPLE.txt").read_bytes()
        if digest(image) != pack["free"][stem]["sha256"] or digest(terms) != pack["license_sha256"]:
            raise ValueError("Bundled sample or license mismatch for " + item["key"])
    else:
        with zipfile.ZipFile(io.BytesIO(owned[group])) as archive:
            image = archive.read(pack["icon_dir"] + "/" + stem + ".png")
            terms = archive.read(pack["license_path"])
    return image, terms


def export(result, owned, dest, godot):
    # Finish validation and composition before creating a directory.
    payload, files = {}, []
    for row in result["items"]:
        tag, stem = row["key"].split("/")
        filename = "icons/" + tag + "-" + stem + ".png"
        notice = "licenses/" + tag + "-" + row["source"] + ".txt"
        png, terms = read_selected(row, owned)
        payload[filename], payload[notice] = png, terms
        row.update(file=filename, sha256=digest(png), license=notice)
        files.append(filename)
    if godot:
        from hotbar import scene
        payload["Hotbar.tscn"] = scene(files).encode("utf-8")
        result["scene"] = "Hotbar.tscn"
    payload["selection.json"] = (json.dumps(result, ensure_ascii=False, indent=2)+"\n").encode()
    dest.mkdir(parents=True, exist_ok=False)
    for key, content in payload.items():
        path = dest / key
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as handle:
            handle.write(content)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("items", nargs="*", help="Exact names, theme/name keys or free sheet IDs")
    ap.add_argument("--theme", choices=sorted(THEMES), help="Limit every match to this theme")
    ap.add_argument("--list", action="store_true", help="List keys instead of selecting")
    ap.add_argument("--show-packs", action="store_true", help="Include separate paid matches and links")
    ap.add_argument("--owned", action="append", type=Path, default=[], metavar="ZIP",
                    help="Read an original local pack or bundle ZIP. Repeat for multiple archives.")
    ap.add_argument("--out", type=Path, help="Create this new directory when every item is resolved")
    ap.add_argument("--godot", action="store_true", help="Include a Godot 4 Hotbar.tscn for 1 to 8 slots")
    args = ap.parse_args()
    if args.list and (args.items or args.out or args.godot):
        ap.error("--list does not export. Run it separately.")
    if args.godot and not (args.out and 1 <= len(args.items) <= 8):
        ap.error("--godot requires --out and 1 to 8 items.")
    if not args.items and not args.list:
        ap.error("Pass one or more names or use --list.")
    owned = owned_archives(args.owned)
    if args.list:
        groups = {}
        for key, pack in THEMES.items():
            if args.theme and args.theme != key:
                continue
            entry = {"free": sorted(pack["free"])}
            if key in owned or args.show_packs:
                entry["owned" if key in owned else "separate"] = sorted(pack["pack"].keys()-pack["free"].keys())
            groups[key] = entry
        print(json.dumps(groups, indent=2))
        return 0
    rows = [resolve(name,args,owned) for name in args.items]
    ready = all(row["status"]=="ready" for row in rows)
    result = {"ready":ready, "items":rows, "sheet_id_basis":"100-free-rpg-maker-icons.zip",
              "sheet_sha256":CATALOG["sheet_sha256"]}
    if not ready:
        result["exported"] = False
    if any(row["status"] == "choose" for row in rows):
        result["choice_help"] = "Use one exact theme/name key per ambiguous slot. All choices are in options."
    if args.out and ready:
        export(result, owned, args.out, args.godot)
    print(json.dumps(result, ensure_ascii=True, indent=2))
    return 0 if ready else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except FileExistsError:
        sys.exit("Destination already exists. Choose a new folder.")
    except (ValueError, KeyError, OSError, zipfile.BadZipFile) as exc:
        sys.exit(str(exc))
