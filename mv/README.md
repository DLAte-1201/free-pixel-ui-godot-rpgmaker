# Keep lanterns round in RPG Maker MV

**Languages:** [Deutsch](README.de.md) · [Español](README.es.md) · [日本語](README.ja.md) · [Português (Brasil)](README.pt-BR.md) · [简体中文](README.zh-Hans.md)

[<img src="../showcase/seo-gyeongmin.png" width="64" height="64" alt="Seo Gyeongmin">](https://www.youtube.com/watch?v=vmly34p7kMA&t=42s) **Seo Gyeongmin (서경민)** · [ReSeorch.AI](https://reseorch-ai.com/en/) · Hardcoal Games

Winter prices on itch.io end January 5, 2027 at 15:00 UTC. Single packs return to $6.

[![The same three window skins at 15 widths. Stock MV stretches each ornament on the top row. Window Fit repeats them on the bottom row.](Window-widths-MV.gif)](https://reseorch-ai.com/window-fit/)

Stock MV is on top. Window Fit is below. Both rows use the same PNG, window size and icons. Watch the orange lanterns as the menu opens.

[**Get the free MV kit**](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.4.0/Window-Fit-MV.zip) · [Try four skins in your browser](https://reseorch-ai.com/window-fit/) · [Watch the six-second MP4](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/mv/Window-widths-MV.mp4)

[Press kit with video, original screenshots and captions](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/tree/main/mv/press#window-fit-for-rpg-maker-mv)

## Why the border stretches

The two corners take 24 pixels each. At 96 pixels wide the middle strip fits exactly. At 336 pixels the same 48-pixel strip has to fill 288 pixels. MV stretches it sixfold. Window Fit repeats whole ornaments and leaves the gaps to the rail.

We captured each row separately in the MV 1.6.1 community runtime. The demo cycles through 15 widths per skin. It adds or removes pairs of icons as space changes. The demo layout and resizing are separate from the plugin.

**Thai Night at 96 pixels.** The plugin mirrors the yellow lantern on the right even at this width. This is an exception to the 96-pixel note in the v1.1.0 plugin help. Pasar Malam and Cempasúchil match stock MV at 96 × 96.

## Try the three free skins

Save a PNG as `img/system/Window.png` in a test copy of your project. The PNGs work in MV and MZ. The plugin runs in MV only.

| Free Window.png | Optional pack |
|---|---|
| [Pasar Malam](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/samples/indonesia-pasar-malam-ui/img/system/Window.png) | [Indonesia Pasar Malam · $3.00 winter](https://dlate-1201.itch.io/indonesia-pasar-malam-ui?utm_source=github&utm_medium=mv&utm_campaign=pixel_winter_1219&utm_content=widths) |
| [Cempasúchil](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/samples/dia-de-muertos-pixel-ui/img/system/Window.png) | [Día de Muertos · $6 on Gumroad](https://reseorchai.gumroad.com/l/dia-de-muertos-pixel-ui?utm_source=github&utm_medium=mv&utm_campaign=dia_de_muertos&utm_content=widths) |
| [Night Market](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/samples/thai-night-market-ui/img/system/Window.png) | [Thai Night Market · $6 on Gumroad](https://reseorchai.gumroad.com/l/thai-night-market-ui?utm_source=github&utm_medium=mv&utm_campaign=thai_night_market&utm_content=widths) |

All three packs are already in [World Pixel UI](https://dlate-1201.itch.io/world-pixel-ui-bundle?utm_source=github&utm_medium=mv&utm_campaign=pixel_winter_1219&utm_content=widths_bundle). If you own the bundle, use Part 2, files 05, 06 and 08.

## Compare a full inventory

| MV with the original skin | Same skin with Window Fit |
|---|---|
| [![Long streaks along the inventory edge in stock MV](Lanterns-stock.png)](Lanterns-stock.png) | [![A row of individual paper lanterns over the same items](Lanterns-fit.png)](Lanterns-fit.png) |

Our 720-pixel inventory stretched a 48-pixel strip to 672 pixels. That made each lantern fourteen times as wide. Window Fit repeats whole ornaments across the gap and keeps the corners in place. Both pictures use exactly the same `Window.png`.

[ZIP mirror](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/mv/Window-Fit-MV.zip) · [Watch the 9.6s clip](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/mv/Seven-Windows-MV.mp4) · [Read the plugin](HardcoalWindowFit.js)

## Try it on your own inventory

1. Back up your project's `img/system/Window.png`. Copy `Skins/pasar-malam/Window.png` into the project's `img/system/` folder. Restart playtest and open the inventory.
2. Copy `js/plugins/HardcoalWindowFit.js` into your project's `js/plugins/` folder. Add **HardcoalWindowFit** in Plugin Manager, switch it on, save and restart playtest.
3. Open the same inventory. Switch the plugin off to return to the stock look.

The free download includes seven skins, 100 icons and the optional MV plugin. **Keep your existing IconSet.png** if you already have items in your game. [How to add icons without shifting IDs](../ICONSET.md).

## Seven skins in one scene

[![An inventory and a choice about hiring a parrot, shown with seven window skins](Seven-Windows-MV.gif)](Seven-Windows-MV.mp4)

The parrot is icon 15 on the included sheet. We recorded this scene in the RPG Maker MV 1.6.1 community runtime. The demo uses the separate Galmuri11 font, a custom inventory layout, dialogue and a scripted cursor. Those elements are for the preview.

| Skin | What changes |
|---|---|
| Pasar Malam | The lantern string repeats at its original size. |
| [Thai Night](Night-stock.png) | [The lanterns keep their shape.](Night-fit.png) |
| [Cempasúchil](Marigold-stock.png) | [Whole flags line the top edge.](Marigold-fit.png) |
| [Chart](Chart-stock.png) and Sumi | [Opaque paper with dark ink and no text outline.](Chart-fit.png) |
| Jade and Green Terminal | MV draws the original art as usual. |

**Fit Ornaments** and **Paper Look** can be switched off independently. Both start on. Use the original sheets. Editing their opaque pixels can prevent recognition. Frames smaller than 72 pixels in either direction keep MV's default rendering. For narrow menus, Sawah omits the top pennant below 80 px. Rempah and Songkran keep the stock top edge below 76 px. The plugin is for MV only. [Download just the seven PNG skins for MV or MZ](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.1.0/seven-window-skins.zip).

Run the game in MV playtest or from a web server. Opening a local HTML file can block pixel reads. The plugin compares fully opaque pixels, so changes to translucent pixels alone can still match. If another plugin sets a paper window's opacity to 255, switching skins can restore 192. Turn off Paper Look to let that plugin manage opacity.

## Already have a pack?

Use the Window.png you own. Back up your old plugin and replace js/plugins/HardcoalWindowFit.js with the file from this ZIP. Keep a single entry in Plugin Manager and restart playtest. Your existing icons and palette stay in place.

Version 1.1 supports these nine additional MV borders. The art comes with the packs. No extra purchase is needed if you have the World Pixel UI bundle.

| Pack in Part 2 | Other palettes supported by Fit Ornaments |
|---|---|
| 05 · Thai Night Market | Floating Market, Jasmine Leaf, Songkran |
| 06 · Indonesia Pasar Malam | Pantai, Rempah, Sawah |
| 08 · Día de Muertos | Papel, Plata, Vela |

[See the fitted inventories and compare packs](https://reseorch-ai.com/window-fit/#palettes). The free download still contains seven skins and 100 icons.

## More palettes for the same inventory

Pasar Malam is free. [See the Pantai, Rempah and Sawah windows](../RPG-MAKER.md#indonesia-pasar-malam) in the [Indonesia pack ($3.00 winter)](https://dlate-1201.itch.io/indonesia-pasar-malam-ui?utm_source=github&utm_medium=mv&utm_campaign=pixel_winter_1219&utm_content=indonesia-pasar-malam-ui). World Pixel UI includes this pack too. Window Fit 1.1 also fits the borders on all three of these palettes.

Chart is free. Brass, Storm and Tropic use the standard MV renderer. [Compare Brass, Storm and Tropic on the same inventory](../RPG-MAKER.md#age-of-sail). The [Age of Sail pack on itch.io](https://dlate-1201.itch.io/age-of-sail-pixel-ui?utm_source=github&utm_medium=mv&utm_campaign=pixel_winter_1219&utm_content=age-of-sail-pixel-ui) includes all four for $3.00 during the winter sale (usually $6). If you own World Pixel UI, look for file 07 in Part 2. You already have it.

The free art is under [CC BY 4.0](../LICENSE.md). Use it, change it and share it, also commercially, with this credit: "Pixel UI by Gyeongmin Seo (Hardcoal Games), CC BY 4.0". Each folder includes its licence. See the [plugin header](HardcoalWindowFit.js) for the code terms.

[Kit contents and checksum](kit.json) · [Capture details](media.json)
