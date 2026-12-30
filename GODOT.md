# Godot · Amber CRT

**Languages:** [Deutsch](GODOT.de.md) · [Bahasa Indonesia](GODOT.id.md) · [Português (Brasil)](GODOT.pt-BR.md) · [ไทย](GODOT.th.md)

▶ [**Play the World Pixel UI Kit demo in your browser**](https://reseorch-ai.com/pixel-ui-kit/?utm_source=github&utm_medium=godot&utm_campaign=ui_kit) (Godot 4) · [Gumroad](https://reseorchai.gumroad.com/l/world-pixel-ui-kit?utm_source=github&utm_medium=godot&utm_campaign=ui_kit)

[<img src="showcase/seo-gyeongmin.png" width="64" height="64" alt="Seo Gyeongmin">](https://www.youtube.com/watch?v=vmly34p7kMA&t=42s) **Seo Gyeongmin (서경민)** · [ReSeorch.AI](https://reseorch-ai.com/en/) · Hardcoal Games

Winter prices on itch.io end January 5, 2027 at 15:00 UTC. Single packs return to $6.

![Godot buttons change on hover and press. The Music and Subtitles checkboxes switch on and off.](previews/runtime/amber-controls.gif)

[**Download free ZIP**](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.1.0/amber-godot-project.zip) · [Source](samples/retro-pixel-ui-godot) · [Still](previews/runtime/amber.png)

Unzip, import `project.godot` in Godot 4.3+ and press **F5**. Try ticking **Subtitles** in the sample menu.

Building an inventory? [Edit a retro hotbar in your browser](https://agents.reseorch-ai.com/pixel-hotbar#89,91,93,96,97,100) and export a free scene, or [try four ready-made hotbars](HOTBAR.md).

## Skip disabled controls with Tab in Godot 4

Try this in a copy of the [Amber demo scene](samples/retro-pixel-ui-godot/addons/retro_pixel_ui_free/demo.tscn). Both dimmed controls still receive keyboard focus in the original sample. You can skip them without changing the artwork.

1. Under `Margin/Root/Controls`, select `Buttons/Disabled` and `Checks/CheckDisabled`.
2. In the Inspector, set **Focus → Mode** to **None** on both. Leave the other controls alone. [Godot’s focus modes](https://docs.godotengine.org/en/stable/classes/class_control.html#enum-control-focusmode) determine which controls can receive focus.
3. Run the scene, focus **Button**, then press Tab four times. Expect **Toggled → Music → Subtitles → Button**. Shift+Tab should take you back to **Subtitles**. Press Enter to toggle it.

We tested this focus order in Godot 4.7.2. The GIF above shows the original mouse controls. The free project includes everything needed for this exercise.

For three more color palettes, see [Retro Pixel UI](https://dlate-1201.itch.io/retro-pixel-ui?utm_source=github&utm_medium=godot&utm_campaign=amber_keyboard_1220&utm_content=retro-pixel-ui). For all eight packs and the Korean bonus, see the [World Pixel UI Bundle](https://dlate-1201.itch.io/world-pixel-ui-bundle?utm_source=github&utm_medium=godot&utm_campaign=amber_keyboard_1220&utm_content=world-pixel-ui-bundle).

## Use it in your game

Copy `addons/retro_pixel_ui_free` into your project's `addons` folder. Set a parent Control's **Theme** to `amber.tres` and **Texture Filter** to **Nearest**. Button, CheckBox and Label inherit the theme. Use a dark background.

The free project includes Galmuri11, 16 icons and two cursors. [Commercial game use is allowed](samples/retro-pixel-ui-godot/addons/retro_pixel_ui_free/LICENSE.txt). Keep the [font licence](samples/retro-pixel-ui-godot/addons/retro_pixel_ui_free/fonts/OFL.txt) with the font. The free art is under [CC BY 4.0](LICENSE.md). Use it, change it and share it, also commercially, with this credit: "Pixel UI by Gyeongmin Seo (Hardcoal Games), CC BY 4.0".

We captured scripted clicks in Godot 4.7.2. The download needs no scripts or plugins. [How we used AI to make the pack](samples/retro-pixel-ui-godot/addons/retro_pixel_ui_free/README.txt)

## 34 Godot themes

[Retro Pixel UI · $3.00 winter](https://dlate-1201.itch.io/retro-pixel-ui?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=retro-pixel-ui) adds Fantasy, Green Terminal and Ice LCD to Amber. [Compare all four](#retro-pixel-ui).

[World Pixel UI Bundle · USD 9](https://dlate-1201.itch.io/world-pixel-ui-bundle?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=bundle). Includes all eight packs plus Hanji and Dancheong.

[Bundle on Gumroad](https://reseorchai.gumroad.com/l/world-pixel-ui-bundle?utm_source=github&utm_medium=demo&utm_campaign=amber_crt&utm_content=bundle) · [Watch the mascots and inventory in motion](README.md#world-pixel-ui-bundle)

The paid themes below use the same 240 × 112 menu in Godot 4.7.2. Each theme supplies its own Panel background. Dimmed controls are disabled.

For a paid theme, copy its entire folder from `godot/` to your project root. Use a Panel behind the controls to keep the text legible on light palettes.

[Buttons and cursors](PARTS.md) · [Compare prices](README.md#compare-prices) · [RPG Maker skins](RPG-MAKER.md) · [All samples](README.md)

[Retro Pixel UI](#retro-pixel-ui) · [Korean Dancheong](#korean-dancheong) · [Age of Sail](#age-of-sail) · [India Festival](#india-festival) · [China Festival](#china-festival) · [Wafu Teahouse](#wafu-teahouse) · [Thai Night Market](#thai-night-market) · [Indonesia Pasar Malam](#indonesia-pasar-malam) · [Día de Muertos](#día-de-muertos)

## Retro Pixel UI

[Free Amber demo](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.1.0/amber-godot-project.zip) · [Full pack · $3.00 winter on itch.io](https://dlate-1201.itch.io/retro-pixel-ui?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=retro-pixel-ui)

Install under `res://retro_ui/`.

| **Amber CRT** · `amber.tres` | **Fantasy** · `fantasy.tres` |
|:--|:--|
| [![Amber CRT in Godot](previews/compare/godot/retro-amber.png)](previews/compare/godot/retro-amber.png) | [![Fantasy in Godot](previews/compare/godot/retro-fantasy.png)](previews/compare/godot/retro-fantasy.png) |

| **Green Terminal** · `green.tres` | **Ice LCD** · `ice.tres` |
|:--|:--|
| [![Green Terminal in Godot](previews/compare/godot/retro-green.png)](previews/compare/godot/retro-green.png) | [![Ice LCD in Godot](previews/compare/godot/retro-ice.png)](previews/compare/godot/retro-ice.png) |

## Korean Dancheong

Bundle exclusive · [World Pixel UI Bundle · USD 9](https://dlate-1201.itch.io/world-pixel-ui-bundle?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=world-pixel-ui-bundle) · [Gumroad](https://reseorchai.gumroad.com/l/world-pixel-ui-bundle?utm_source=github&utm_medium=readme&utm_campaign=world_pixel_ui) · [Watch the mascots and inventory in motion](README.md#world-pixel-ui-bundle)

Install under `res://korea_bonus/`.

| **Dancheong** · `dancheong.tres` | **Hanji** · `hanji.tres` |
|:--|:--|
| [![Dancheong in Godot](previews/compare/godot/korea-dancheong.png)](previews/compare/godot/korea-dancheong.png) | [![Hanji in Godot](previews/compare/godot/korea-hanji.png)](previews/compare/godot/korea-hanji.png) |

## Age of Sail

[Free PNG sample](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/age-of-sail-pixel-ui-free-sample.zip) · [Full pack · $3.00 winter on itch.io](https://dlate-1201.itch.io/age-of-sail-pixel-ui?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=age-of-sail-pixel-ui)

Install under `res://sail_ui/`.

| **Brass** · `brass.tres` | **Chart** · `chart.tres` |
|:--|:--|
| [![Brass in Godot](previews/compare/godot/sail-brass.png)](previews/compare/godot/sail-brass.png) | [![Chart in Godot](previews/compare/godot/sail-chart.png)](previews/compare/godot/sail-chart.png) |

| **Storm** · `storm.tres` | **Tropic** · `tropic.tres` |
|:--|:--|
| [![Storm in Godot](previews/compare/godot/sail-storm.png)](previews/compare/godot/sail-storm.png) | [![Tropic in Godot](previews/compare/godot/sail-tropic.png)](previews/compare/godot/sail-tropic.png) |

## India Festival

[Free PNG sample](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/india-festival-pixel-ui-free-sample.zip) · [Full pack · $3.00 winter on itch.io](https://dlate-1201.itch.io/india-festival-pixel-ui?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=india-festival-pixel-ui)

Install under `res://india_ui/`.

| **Ganesh Chaturthi** · `chaturthi.tres` | **Diwali** · `diwali.tres` |
|:--|:--|
| [![Ganesh Chaturthi in Godot](previews/compare/godot/india-chaturthi.png)](previews/compare/godot/india-chaturthi.png) | [![Diwali in Godot](previews/compare/godot/india-diwali.png)](previews/compare/godot/india-diwali.png) |

| **Holi** · `holi.tres` | **Temple** · `temple.tres` |
|:--|:--|
| [![Holi in Godot](previews/compare/godot/india-holi.png)](previews/compare/godot/india-holi.png) | [![Temple in Godot](previews/compare/godot/india-temple.png)](previews/compare/godot/india-temple.png) |

## China Festival

[Free PNG sample](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/china-festival-pixel-ui-free-sample.zip) · [Full pack · $3.00 winter on itch.io](https://dlate-1201.itch.io/china-festival-pixel-ui?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=china-festival-pixel-ui)

Install under `res://china_ui/`.

| **Ink Wash** · `inkwash.tres` | **Jade** · `jade.tres` |
|:--|:--|
| [![Ink Wash in Godot](previews/compare/godot/china-inkwash.png)](previews/compare/godot/china-inkwash.png) | [![Jade in Godot](previews/compare/godot/china-jade.png)](previews/compare/godot/china-jade.png) |

| **Lacquer** · `lacquer.tres` | **Porcelain** · `porcelain.tres` |
|:--|:--|
| [![Lacquer in Godot](previews/compare/godot/china-lacquer.png)](previews/compare/godot/china-lacquer.png) | [![Porcelain in Godot](previews/compare/godot/china-porcelain.png)](previews/compare/godot/china-porcelain.png) |

## Wafu Teahouse

[Free PNG sample](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/wafu-teahouse-ui-free-sample.zip) · [Full pack · $3.00 winter on itch.io](https://dlate-1201.itch.io/wafu-teahouse-ui?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=wafu-teahouse-ui) · [¥500 on BOOTH](https://booth.pm/ja/items/9376337)

Install under `res://wafu_ui/`.

| **Ai** · `ai.tres` | **Sakura** · `sakura.tres` |
|:--|:--|
| [![Ai in Godot](previews/compare/godot/wafu-ai.png)](previews/compare/godot/wafu-ai.png) | [![Sakura in Godot](previews/compare/godot/wafu-sakura.png)](previews/compare/godot/wafu-sakura.png) |

| **Shu** · `shu.tres` | **Sumi** · `sumi.tres` |
|:--|:--|
| [![Shu in Godot](previews/compare/godot/wafu-shu.png)](previews/compare/godot/wafu-shu.png) | [![Sumi in Godot](previews/compare/godot/wafu-sumi.png)](previews/compare/godot/wafu-sumi.png) |

## Thai Night Market

[Free PNG sample](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/thai-night-market-ui-free-sample.zip) · [Full pack · $6 on Gumroad](https://reseorchai.gumroad.com/l/thai-night-market-ui?utm_source=github&utm_medium=godot&utm_campaign=thai_night_market&utm_content=thai-night-market-ui)

Install under `res://thai_ui/`.

| **Floating Market** · `floating_market.tres` | **Jasmine Leaf** · `jasmine_leaf.tres` |
|:--|:--|
| [![Floating Market in Godot](previews/compare/godot/thai-floating_market.png)](previews/compare/godot/thai-floating_market.png) | [![Jasmine Leaf in Godot](previews/compare/godot/thai-jasmine_leaf.png)](previews/compare/godot/thai-jasmine_leaf.png) |

| **Night Market** · `night_market.tres` | **Songkran** · `songkran.tres` |
|:--|:--|
| [![Night Market in Godot](previews/compare/godot/thai-night_market.png)](previews/compare/godot/thai-night_market.png) | [![Songkran in Godot](previews/compare/godot/thai-songkran.png)](previews/compare/godot/thai-songkran.png) |

## Indonesia Pasar Malam

[<img src="previews/runtime/Pip-four-palettes.gif" width="315" alt="Under strings of lanterns, a turtle waves next to a satay skewer. The cursor skips to a cake and then a green parcel. The shop changes from blue to teal to green to red. Pip takes a bite, a heart pops up and Pip jumps.">](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/previews/runtime/Pip-four-palettes.mp4)

**Pip picks a snack** · [Watch all four palettes in 4 seconds](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/previews/runtime/Pip-four-palettes.mp4)

Staged in Godot with the paid pack's art and themes. Bring your own shop logic.

[Free PNG sample](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/indonesia-pasar-malam-ui-free-sample.zip) · [Full pack · $3.00 winter on itch.io](https://dlate-1201.itch.io/indonesia-pasar-malam-ui?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=indonesia-pasar-malam-ui)

Install under `res://indo_ui/`.

| **Pantai** · `pantai.tres` | **Pasar Malam** · `pasar_malam.tres` |
|:--|:--|
| [![Pantai in Godot](previews/compare/godot/indonesia-pantai.png)](previews/compare/godot/indonesia-pantai.png) | [![Pasar Malam in Godot](previews/compare/godot/indonesia-pasar_malam.png)](previews/compare/godot/indonesia-pasar_malam.png) |

| **Rempah** · `rempah.tres` | **Sawah** · `sawah.tres` |
|:--|:--|
| [![Rempah in Godot](previews/compare/godot/indonesia-rempah.png)](previews/compare/godot/indonesia-rempah.png) | [![Sawah in Godot](previews/compare/godot/indonesia-sawah.png)](previews/compare/godot/indonesia-sawah.png) |

## Día de Muertos

[Free PNG sample](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/dia-de-muertos-pixel-ui-free-sample.zip) · [Full pack · $6 on Gumroad](https://reseorchai.gumroad.com/l/dia-de-muertos-pixel-ui?utm_source=github&utm_medium=godot&utm_campaign=dia_de_muertos&utm_content=dia-de-muertos-pixel-ui)

Install under `res://muertos_ui/`.

| **Cempasúchil** · `cempasuchil.tres` | **Papel** · `papel.tres` |
|:--|:--|
| [![Cempasúchil in Godot](previews/compare/godot/muertos-cempasuchil.png)](previews/compare/godot/muertos-cempasuchil.png) | [![Papel in Godot](previews/compare/godot/muertos-papel.png)](previews/compare/godot/muertos-papel.png) |

| **Plata** · `plata.tres` | **Vela** · `vela.tres` |
|:--|:--|
| [![Plata in Godot](previews/compare/godot/muertos-plata.png)](previews/compare/godot/muertos-plata.png) | [![Vela in Godot](previews/compare/godot/muertos-vela.png)](previews/compare/godot/muertos-vela.png) |

[World Pixel UI Bundle · USD 9](https://dlate-1201.itch.io/world-pixel-ui-bundle?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=world-pixel-ui-bundle) · [Gumroad](https://reseorchai.gumroad.com/l/world-pixel-ui-bundle?utm_source=github&utm_medium=readme&utm_campaign=world_pixel_ui) · [Watch the mascots and inventory in motion](README.md#world-pixel-ui-bundle) · [Free samples and licences](README.md#files-and-licence) · [File index](compare.json)

The comparison tables show the paid editions. Each pack has its own licence. India, China and Día de Muertos include additional respectful-use terms. The guides contain previews only.
