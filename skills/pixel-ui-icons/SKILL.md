---
name: pixel-ui-icons
description: "Select and export ReSeorch.AI pixel inventory icons by name or RPG Maker MV/MZ sheet ID. Use for matching a game item list to PNGs, checking the free icon sheet or building a Godot 4 hotbar from these samples."
---

# Pixel UI Icons

Run the commands from this skill folder with Python 3.10+ and the standard library. No account or network is needed. The picker reads only the bundled samples and any archive explicitly supplied.

## Select

```sh
python scripts/pick.py --list
python scripts/pick.py --theme sail compass "tall ship" anchor
python scripts/pick.py wafu/koi china/koi 14
python scripts/pick.py koi coconut
```

- Use the actual item names from the request. Names accept spaces, underscores, hyphens or a .png suffix. Inspect `--list` when a synonym might fit. Keep substitutions visible.
- Read the JSON even on exit 1. For `choose`, list every returned key unless the user specified a style. Run unrelated items without a theme filter. A `missing` result only covers the searched files. Resolve all slots before exporting. The picker never silently drops an item.
- If asked whether a pack includes something outside the free set, check the offline index with `python scripts/pick.py --theme sail --show-packs whale` or the corresponding theme and subject. This looks up names without purchasing or downloading anything. A free-only request needs no store links.
- `sheet_id` refers only to the studio’s [100-icon sheet](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/blob/main/ICONSET.md). Slot zero is blank. Local game sheets and merged sheets can use different IDs.

## Export

Pass a new folder as the destination. Fit the command to the user’s project. The script writes original PNGs under `icons/`, their licenses under `licenses/` and the ordered choices in `selection.json`. The same file can occupy multiple slots.

```sh
python scripts/pick.py --theme sail compass "tall ship" parrot --godot --out my-bar
```

`--godot` adds a script-free Godot 4 scene for one to eight slots. Keep the output folder together when placing it in a project. Texture paths are relative to the scene and were tested in nested folders on Godot 4.7.2. Open `Hotbar.tscn` after the PNGs import. The scene handles selection. The game supplies item behavior. Omit the flag for PNGs alone. For RPG Maker, use the sheet guide above and preserve existing IDs.

## Editions

Prefer the free edition. Use `--owned path/to/pack.zip` only for a local archive the user has supplied for this purpose. Repeat for both parts of a split bundle. Original hashes remain valid. For a rebuilt ZIP the picker checks the licence, sheet and every catalogued icon against its sheet pixels. This verifies compatibility, not ownership. Use only studio downloads. The free sample remains the default for shared names.

If the user wants to check additional packs, `--show-packs` includes matching paid filenames and store links with campaign tags. A `separate` result has no exportable file in the current selection. Report only relevant options and check current prices before quoting them. The tool never opens a store, transmits a query or buys anything.

The free icons are under CC BY 4.0. They can be used, changed and shared, also commercially, with this credit: "Pixel UI by Gyeongmin Seo (Hardcoal Games), CC BY 4.0", https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker. Keep the original notices. Use the included pack license for files from owned editions.

Before buying, run python scripts/check.py --theme sail compass whale parrot from the picker folder. Read each slot, release and export command. Use theme/name for ambiguous choices. The command assumes the named ZIPs are in this folder and wharf is new. assets/bar-releases.json contains the same lookup data.

After F5, press Tab to focus Slot1, then Right and Enter to select Slot2. In a host game, call `hotbar.get_node("Tray/Slots/Slot1").grab_focus.call_deferred()` when opening the bar.
