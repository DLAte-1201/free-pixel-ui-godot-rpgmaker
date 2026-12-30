# Free pixel hotbars for Godot 4

**Languages:** [Deutsch](HOTBAR.de.md) · [Español](HOTBAR.es.md) · [Bahasa Indonesia](HOTBAR.id.md) · [日本語](HOTBAR.ja.md) · [Português (Brasil)](HOTBAR.pt-BR.md) · [ไทย](HOTBAR.th.md) · [简体中文](HOTBAR.zh-Hans.md)

[![Six inventory slots in Godot. The selection moves across a ship's supplies, a Thai night market, a Japanese teahouse and a retro menu.](previews/runtime/godot-hotbars.gif)](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/pixel-hotbars-godot.zip)

**[Download the four Godot scenes](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/pixel-hotbars-godot.zip)** · [Edit a bar online](https://agents.reseorch-ai.com/pixel-hotbar) · [Offline picker](#make-your-own-bar) · [Browse all 100](ICONS.md)

Unzip the project, import `project.godot` and press **F5**. After F5, press Tab to focus Slot1, then Right and Enter to select Slot2. In a host game, call `hotbar.get_node("Tray/Slots/Slot1").grab_focus.call_deferred()` when opening the bar. The gold border marks your selection. Your game decides what a selected item does.

## Use one in your game

Copy a folder from `ui/panels/` into your Godot project. Open its `Hotbar.tscn` or add it as a child of a Control. Each six-slot bar takes 464 × 86 pixels. Keep its `icons` folder beside it. Every slot is a native Button. Connect its `pressed` signal to your own item logic.

| Folder | Six free icons | Optional full pack |
|---|---|---|
| sail · [Edit](https://agents.reseorch-ai.com/pixel-hotbar#23,14,17,15,22,24) | Tall ship, compass, chart, parrot, spyglass, treasure chest | [Age of Sail](https://dlate-1201.itch.io/age-of-sail-pixel-ui?utm_source=github&utm_medium=demo&utm_campaign=pixel_hotbars) |
| thai · [Edit](https://agents.reseorch-ai.com/pixel-hotbar#48,42,40,43,37,47) | Tuk-tuk, mango sticky rice, elephant, basket, boat noodles, iced tea | [Thai Night Market](https://reseorchai.gumroad.com/l/thai-night-market-ui?utm_source=github&utm_medium=demo&utm_campaign=pixel_hotbars) |
| wafu · [Edit](https://agents.reseorch-ai.com/pixel-hotbar#8,2,5,6,12,3) | Paper lantern, bento, koi, lucky cat, teapot, dango | [Wafu Teahouse](https://dlate-1201.itch.io/wafu-teahouse-ui?utm_source=github&utm_medium=demo&utm_campaign=pixel_hotbars) |
| retro · [Edit](https://agents.reseorch-ai.com/pixel-hotbar#89,91,93,96,97,100) | Bag, book, chat, clock, coin, flag | [Retro Pixel UI](https://dlate-1201.itch.io/retro-pixel-ui?utm_source=github&utm_medium=demo&utm_campaign=pixel_hotbars) |

The sample project runs without plugins or scripts. We recorded the 24 selections in Godot 4.7.2 and timed the loop for this page.

## Make your own bar

[Build a hotbar in your browser](https://agents.reseorch-ai.com/pixel-hotbar). Pick a slot, tap an icon and export a ZIP. Copy the PixelHotbar folder into your Godot 4.3+ project. It includes the scene, the PNGs you picked and their licenses. The browser builds the file on your device. No sign-in or upload required.

**[Get the offline picker](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/pixel-ui-icons.zip)** with the 100 original free PNGs and their licenses. Unzip it, open the `pixel-ui-icons` folder and run these commands with Python 3.10 or later. No Python packages, game account or online service needed.

```sh
python scripts/pick.py --list
python scripts/pick.py --theme sail "tall ship" compass "sea chart" parrot spyglass "treasure chest" --godot --out harbor
```

The second command creates the bar shown first in the clip. Use one to eight slots. The destination must be new. Omit `--godot` to export just the PNGs, licenses and a JSON index. Each original PNG keeps its 16 × 16 or 32 × 32 resolution.

For **RPG Maker MV and MZ**, read `sheet_id` in `selection.json`. The harbor bar uses IDs **23, 14, 17, 15, 22, 24** on our [free sheet](ICONSET.md). Use the new IDs if you append it to another sheet.

## Does the pack have a whale?

Before buying, run `python scripts/check.py --theme sail compass whale parrot` from the picker folder. It names the source of each slot, the pack you would need and the export command. Use `theme/name` when a name exists in more than one pack. The export command assumes that the named ZIPs are in this folder and that the folder `wharf` does not exist yet. `assets/bar-releases.json` holds the same data.

```sh
python scripts/pick.py --theme sail --show-packs whale
```

The whale is one of 48 icons in the [Age of Sail pack (regular US$6)](https://dlate-1201.itch.io/age-of-sail-pixel-ui?utm_source=github&utm_medium=example&utm_campaign=pixel_hotbars). The 12 free maritime icons include the ship and parrot. The full pack is also in Part 2 of the [World Pixel UI Bundle](https://dlate-1201.itch.io/world-pixel-ui-bundle?utm_source=github&utm_medium=example&utm_campaign=pixel_hotbars) as file 07. Buy it only once.

Already own the pack? Supply your original ZIP locally. Substitute its path in this command.

```sh
python scripts/pick.py --theme sail compass whale parrot --owned "age-of-sail-pixel-ui-4-palettes.zip" --godot --out wharf
```

Original hashes remain valid. For a rebuilt ZIP the picker checks the licence, sheet and every catalogued icon against its sheet pixels. This verifies compatibility, not ownership. Use only studio downloads. Repeat --owned for multiple files. Free files take priority. For the extra choices, the picker uses one palette per pack. The public download contains no paid icons.

## Use with an assistant

The [Agent Skill](skills/pixel-ui-icons/SKILL.md) uses the same offline picker. From your project folder, use the [skills CLI](https://skills.sh/docs) to fetch the picker, 100 icons and their licences in one 97 KB archive.

```sh
npx skills add https://agents.reseorch-ai.com --skill pixel-ui-icons
```

[Check the archive digest](https://agents.reseorch-ai.com/.well-known/agent-skills/index.json) · [Compare four inventories](showcase/README.md)

For a GitHub install, use `npx skills add DLAte-1201/free-pixel-ui-godot-rpgmaker --skill pixel-ui-icons`. Both sources provide the same files.

> Use $pixel-ui-icons to make a six-slot Godot hotbar with a tall ship, compass, sea chart, parrot, spyglass and treasure chest. Use free nautical art, keep this order and put the result in a new folder.

The picker does not send your file names or searches anywhere. Installation through the CLI uses the network. Optional store links include a campaign tag.

ReSeorch.AI sells the full packs. We made the scenes, tools and artwork with AI assistance. The free art is under [CC BY 4.0](LICENSE.md). Use it, change it and share it, also commercially, with this credit: "Pixel UI by Gyeongmin Seo (Hardcoal Games), CC BY 4.0". The original notices in each folder cover the artwork.
