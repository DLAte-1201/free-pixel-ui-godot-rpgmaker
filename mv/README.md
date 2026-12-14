# Keep lanterns round in RPG Maker MV

[**Compare four skins in your browser**](https://reseorch-ai.com/window-fit/) · [**Download Window Fit for MV**](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.4.0/Window-Fit-MV.zip) · [ZIP mirror](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/mv/Window-Fit-MV.zip) · [Watch the 9.6s clip](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/mv/Seven-Windows-MV.mp4) · [Read the plugin](HardcoalWindowFit.js)

| MV with the original skin | Same skin with Window Fit |
|---|---|
| [![Long streaks along the inventory edge in stock MV](Lanterns-stock.png)](Lanterns-stock.png) | [![A row of individual paper lanterns over the same items](Lanterns-fit.png)](Lanterns-fit.png) |

Our 720-pixel inventory stretched a 48-pixel strip to 672 pixels. That made each lantern fourteen times as wide. Window Fit repeats whole ornaments across the gap and keeps the corners in place. Both pictures use exactly the same `Window.png`.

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

Pasar Malam is free. [See the Pantai, Rempah and Sawah windows](../RPG-MAKER.md#indonesia-pasar-malam) in the [$6 Indonesia pack](https://dlate-1201.itch.io/indonesia-pasar-malam-ui?utm_source=github&utm_medium=mv_guide&utm_campaign=window_fit). World Pixel UI includes this pack too. Window Fit 1.1 also fits the borders on all three of these palettes.

Chart is free. Brass, Storm and Tropic use the standard MV renderer. [Compare Brass, Storm and Tropic on the same inventory](../RPG-MAKER.md#age-of-sail). The [Age of Sail pack on itch.io](https://dlate-1201.itch.io/age-of-sail-pixel-ui?utm_source=github&utm_medium=mv_guide&utm_campaign=window_fit) costs $6 and includes all four. If you own World Pixel UI, look for file 07 in Part 2. You already have it.

You can edit the included art and use it in commercial games without credit. Keep it inside your game. Each folder includes its licence. See the [plugin header](HardcoalWindowFit.js) for the code terms.

Hardcoal Games used AI-assisted Python scripts to draw the original artwork and Claude to write the optional plugin. [Kit contents and checksum](kit.json) · [Capture details](media.json)
