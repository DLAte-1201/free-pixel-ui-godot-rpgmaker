# 100 free icons for RPG Maker MV and MZ

**Languages:** [Deutsch](ICONSET.de.md) · [Español](ICONSET.es.md) · [Bahasa Indonesia](ICONSET.id.md) · [日本語](ICONSET.ja.md) · [Português (Brasil)](ICONSET.pt-BR.md) · [ไทย](ICONSET.th.md) · [简体中文](ICONSET.zh-Hans.md)

[<img src="showcase/seo-gyeongmin.png" width="64" height="64" alt="Seo Gyeongmin">](https://www.youtube.com/watch?v=vmly34p7kMA&t=42s) **Seo Gyeongmin (서경민)** · [ReSeorch.AI](https://reseorch-ai.com/en/) · Hardcoal Games

**Need the matching menus?** [Compare the free and paid palettes](README.md#world-pixel-ui-bundle) or [see individual full packs](ICONS.md).

[![Watch four working inventory menus with different icons, frames and mascots](showcase/World-Pixel-UI.gif)](showcase/README.md)

[**Download all 100 icons in one ZIP ↓**](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.2.0/100-free-rpg-maker-icons.zip) · [Seven free window skins](RPG-MAKER.md) · [Browse all samples](README.md)

The ZIP contains `IconSet.png`, a CSV index and the licences for eight free samples. The first slot is empty. IDs 1–100 each contain a different icon. The free art is under [CC BY 4.0](LICENSE.md). Use it, change it and share it, also commercially, with this credit: "Pixel UI by Gyeongmin Seo (Hardcoal Games), CC BY 4.0". The icons are drawn by our own Python scripts, which were written with the help of AI.

## Find one picture

[Search by name or sheet ID](https://agents.reseorch-ai.com/pixel-hotbar#23,14,17,15,22,24) in your browser. Try `23` for the tall ship. **Export Godot scene** includes the selected PNGs and licences. [Offline picker](HOTBAR.md#make-your-own-bar)

[**Pick one of 100 PNGs by picture**](ICONS.md) and save it at its original size.

[**See all 100 icons with their numbers**](pixel-icon-guide.pdf) · [Download the one-page PDF](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/pixel-icon-guide.pdf)

Open the PDF in a reader and select a picture to download its original PNG. The Indian and retro originals are 16 × 16. The other six sets are 32 × 32. Each row links to the licence for that set.

For JSON results, search by [food](https://agents.reseorch-ai.com/api/products?q=food%20icons&max_usd=0), [Mexican sugar skull](https://agents.reseorch-ai.com/api/products?q=Mexican%20sugar%20skull&max_usd=0) or [icon 32](https://agents.reseorch-ai.com/api/products?q=icon%2032&max_usd=0). Each result in `icon_matches` has the original PNG URL, file size, checksum, licence and standalone sheet ID.

## Use the sheet

**Starting with an empty database?** Back up `img/system/IconSet.png`, put the new sheet there and restart playtest. You can use the prebuilt sheet without installing anything.

**Already using icons?** Keep your existing sheet. Save the [Python tool](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/join_icons.py) beside the ZIP. Use Python 3.10 or newer. Change the first path to point to your game.

```sh
python -m pip install "Pillow>=9.1"
python join_icons.py --base "My Game/img/system/IconSet.png" 100-free-rpg-maker-icons.zip --out merged
```

## Add icons without changing existing IDs

[Download the Python tool](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/join_icons.py) · [Read the source](join_icons.py)

Keep the pictures already assigned to your items. The tool reads your current `IconSet.png`, adds rows below it and writes a **new folder** with the combined sheet and an ID map. It runs locally. Your project stays untouched.

## Try 12 icons for free

Save [Wafu Teahouse](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/wafu-teahouse-ui-free-sample.zip) and `join_icons.py` in the same folder. Open a terminal there. Use Python 3.10 or newer.

```sh
python -m pip install "Pillow>=9.1"
python join_icons.py --new wafu-teahouse-ui-free-sample.zip --out teahouse
```

Open `teahouse/IconSet.png`. Slot 0 stays blank and IDs 1–12 contain the icons. Use `--new` for a trial or an empty game. For an existing project, start with `--base`.

## Keep your game's icons

Change the first path to your project's sheet. Add as many individual packs as you need, in the order you want.

```sh
python join_icons.py --base "My Game/img/system/IconSet.png" wafu-teahouse-ui-free-sample.zip age-of-sail-pixel-ui-free-sample.zip --out combined
```

If your original sheet has 20 rows, IDs 0–319 keep their pictures. The two samples add IDs 320–343.

1. Check `combined/ids.csv` for the source number, filename and new ID. For a sheet, the old ID is the position on that incoming sheet.
2. Back up the existing sheet outside your project. Test the new `IconSet.png` in a copy of the game's `img/system` folder.
3. Restart playtest. Check a familiar item, then assign one of the new IDs to a test item.

### Six free ZIPs with 12 icons each

[Wafu Teahouse](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/wafu-teahouse-ui-free-sample.zip) · [Age of Sail](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/age-of-sail-pixel-ui-free-sample.zip) · [China Festival](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/china-festival-pixel-ui-free-sample.zip) · [Thai Night Market](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/thai-night-market-ui-free-sample.zip) · [Pasar Malam](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/indonesia-pasar-malam-ui-free-sample.zip) · [Día de Muertos](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/dia-de-muertos-pixel-ui-free-sample.zip)

### Using full sheets

The [Retro Pixel Icon Set · $2](https://reseorchai.gumroad.com/l/maker-iconset-48?utm_source=github&utm_medium=guide&utm_campaign=iconset) contains 48 designs in Fantasy and Amber. Use its ZIP for Fantasy or pass the extracted `IconSet_amber.png` for Amber. You can also pass both together.

The same set is available on [BOOTH for ¥250](https://booth.pm/ja/items/9376250). Free IDs 85–100 match 16 Amber icons exactly, in a different order. If you only need those 16, the free sheet has them. Check the slot IDs before replacing an existing sheet.

```sh
python join_icons.py --base "My Game/img/system/IconSet.png" maker-iconset-48.zip --out retro
```

A full sheet keeps its padding. On a 20-row base the first design lands at 321 because the incoming sheet has an empty slot 0. Use the map to see where each visible icon went.

#### Standalone sheet IDs for the 16 shared icons

Free sheet ID is the slot on the free `IconSet.png`. Amber ID is the slot on the standalone `IconSet_amber.png`. Neither is an ID after `join_icons.py` adds rows.

| Free sheet ID | Amber ID | Icon |
|---:|---:|:--|
| 85 | 48 | <img src="samples/retro-pixel-ui/sprites/amber/icons/arrow_down.png" width="32" alt=""> arrow_down |
| 86 | 45 | <img src="samples/retro-pixel-ui/sprites/amber/icons/arrow_left.png" width="32" alt=""> arrow_left |
| 87 | 46 | <img src="samples/retro-pixel-ui/sprites/amber/icons/arrow_right.png" width="32" alt=""> arrow_right |
| 88 | 47 | <img src="samples/retro-pixel-ui/sprites/amber/icons/arrow_up.png" width="32" alt=""> arrow_up |
| 89 | 21 | <img src="samples/retro-pixel-ui/sprites/amber/icons/bag.png" width="32" alt=""> bag |
| 90 | 16 | <img src="samples/retro-pixel-ui/sprites/amber/icons/bomb.png" width="32" alt=""> bomb |
| 91 | 20 | <img src="samples/retro-pixel-ui/sprites/amber/icons/book.png" width="32" alt=""> book |
| 92 | 3 | <img src="samples/retro-pixel-ui/sprites/amber/icons/bow.png" width="32" alt=""> bow |
| 93 | 34 | <img src="samples/retro-pixel-ui/sprites/amber/icons/chat.png" width="32" alt=""> chat |
| 94 | 41 | <img src="samples/retro-pixel-ui/sprites/amber/icons/check.png" width="32" alt=""> check |
| 95 | 8 | <img src="samples/retro-pixel-ui/sprites/amber/icons/chest.png" width="32" alt=""> chest |
| 96 | 36 | <img src="samples/retro-pixel-ui/sprites/amber/icons/clock.png" width="32" alt=""> clock |
| 97 | 9 | <img src="samples/retro-pixel-ui/sprites/amber/icons/coin.png" width="32" alt=""> coin |
| 98 | 18 | <img src="samples/retro-pixel-ui/sprites/amber/icons/compass.png" width="32" alt=""> compass |
| 99 | 42 | <img src="samples/retro-pixel-ui/sprites/amber/icons/cross.png" width="32" alt=""> cross |
| 100 | 37 | <img src="samples/retro-pixel-ui/sprites/amber/icons/flag.png" width="32" alt=""> flag |

## File formats and automation

- Standard 512px-wide sheets with 16 columns of 32px squares. The tool caps output height at 8192px. Custom grids need a different layout.
- Each ZIP uses one `IconSet.png` or, if absent, the PNGs in `sprites/icons/`. Unpack outer bundles first. Choose a single PNG directly if a ZIP contains multiple sheets.
- For loose icons, pass a folder of 32×32 or 16×16 PNGs. Files load in name order. Small icons scale up with nearest-neighbor sampling.
- Replace `--out combined` with `--dry-run` for JSON on stdout without creating files. A normal run saves the same map to `ids.json`, including file hashes for the base and output. Source numbers start at 1. Empty cells have no map entry.
- Each run requires a new destination. To change the selection, rerun from your original base. The tool checks for identical whole inputs within one run. It does not search inside an earlier merge for duplicates.

We tested RPG Maker MV's icon drawing against the original pixels for 64 existing slots and all 100 new icons. A separate run covered 386 additions from mixed packs. For MZ, check that your [IconSet.png](https://rpgmakerofficial.com/product/MZ_help-en/01_11_01.html) uses the grid above. Our runtime test covered MV only.

Keep the original licence for each asset. Use the combined art in your game according to those terms. Keep merged sheets containing restricted assets out of public repositories.
