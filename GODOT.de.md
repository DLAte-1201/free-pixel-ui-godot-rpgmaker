# Godot · Amber CRT

▶ [**World Pixel UI Kit: Demo direkt im Browser ausprobieren**](https://reseorch-ai.com/pixel-ui-kit/?utm_source=github&utm_medium=godot&utm_campaign=ui_kit) (Godot 4) · [Gumroad](https://reseorchai.gumroad.com/l/world-pixel-ui-kit?utm_source=github&utm_medium=godot&utm_campaign=ui_kit)

[<img src="showcase/seo-gyeongmin.png" width="64" height="64" alt="Seo Gyeongmin">](https://www.youtube.com/watch?v=vmly34p7kMA&t=42s) **Seo Gyeongmin (서경민)** · [ReSeorch.AI](https://reseorch-ai.com/en/) · Hardcoal Games

Die Winter-Angebote auf itch.io enden am 5. Januar 2027 um 15:00 UTC. Einzelpakete kosten wieder $6.

![Godot-Buttons ändern ihr Aussehen beim Hovern und Klicken. Die Musik- und Untertitel-Checkboxen lassen sich ein- und ausschalten.](previews/runtime/amber-controls.gif)

[**Kostenlose ZIP herunterladen**](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.1.0/amber-godot-project.zip) · [Quellcode](samples/retro-pixel-ui-godot) · [Screenshot](previews/runtime/amber.png)

Entpacken, `project.godot` in Godot 4.3+ importieren und **F5** drücken. Aktiviere zum Testen **Subtitles** im Beispielmenü.

Baust du gerade ein Inventar? [Bearbeite eine Retro-Hotbar direkt im Browser](https://agents.reseorch-ai.com/pixel-hotbar#89,91,93,96,97,100) und exportiere eine kostenlose Szene, oder [probiere vier fertige Hotbars aus](HOTBAR.de.md).

## Deaktivierte Steuerelemente in Godot 4 mit Tab überspringen

Teste dies in einer Kopie der [Amber Demo-Szene](samples/retro-pixel-ui-godot/addons/retro_pixel_ui_free/demo.tscn). Im Original-Sample erhalten beide abgedunkelten Steuerelemente weiterhin den Tastaturfokus. Du kannst sie überspringen, ohne das Artwork ändern zu müssen.

1. Wähle unter `Margin/Root/Controls` `Buttons/Disabled` und `Checks/CheckDisabled` aus.
2. Setze im Inspector bei beiden **Focus → Mode** auf **None**. Lass die anderen Steuerelemente unverändert. [Godots Fokus-Modi](https://docs.godotengine.org/en/stable/classes/class_control.html#enum-control-focusmode) bestimmen, welche Steuerelemente den Fokus erhalten können.
3. Starte die Szene, setze den Fokus auf **Button** und drücke viermal Tab. Erwartet wird: **Toggled → Music → Subtitles → Button**. Mit Shift+Tab gelangst du zurück zu **Subtitles**. Drücke Enter, um es umzuschalten.

Wir haben diese Fokus-Reihenfolge in Godot 4.7.2 getestet. Das obige GIF zeigt die ursprüngliche Maussteuerung. Das kostenlose Projekt enthält alles, was für diese Übung benötigt wird.

Weitere drei Farbpaletten findest du im [Retro Pixel UI](https://dlate-1201.itch.io/retro-pixel-ui?utm_source=github&utm_medium=godot&utm_campaign=amber_keyboard_1220&utm_content=retro-pixel-ui). Alle acht Packs und den koreanischen Bonus findest du im [World Pixel UI Bundle](https://dlate-1201.itch.io/world-pixel-ui-bundle?utm_source=github&utm_medium=godot&utm_campaign=amber_keyboard_1220&utm_content=world-pixel-ui-bundle).

## So nutzt du es in deinem Spiel

Kopiere `addons/retro_pixel_ui_free` in den `addons`-Ordner deines Projekts. Setze das **Theme** eines übergeordneten Control-Nodes auf `amber.tres` und den **Texture Filter** auf **Nearest**. Button, CheckBox und Label erben das Theme. Verwende einen dunklen Hintergrund.

Das kostenlose Projekt enthält Galmuri11, 16 Icons und zwei Cursor. [Die kommerzielle Nutzung in Spielen ist erlaubt](samples/retro-pixel-ui-godot/addons/retro_pixel_ui_free/LICENSE.txt). Behalte die [Font-Lizenz](samples/retro-pixel-ui-godot/addons/retro_pixel_ui_free/fonts/OFL.txt) zusammen mit der Schriftart bei. Die kostenlosen Bilder stehen unter [CC BY 4.0](LICENSE.md). Sie dürfen diese nutzen, verändern und teilen, auch kommerziell, mit diesem Credit: "Pixel UI by Gyeongmin Seo (Hardcoal Games), CC BY 4.0".

Wir haben die geskripteten Klicks in Godot 4.7.2 aufgenommen. Der Download benötigt keine Skripte oder Plugins. [Wie wir KI zur Erstellung des Packs genutzt haben](samples/retro-pixel-ui-godot/addons/retro_pixel_ui_free/README.txt)

## 34 Godot-Themes

[Retro Pixel UI · $3.00 Winter](https://dlate-1201.itch.io/retro-pixel-ui?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=retro-pixel-ui) erweitert Amber um Fantasy, Green Terminal und Ice LCD. [Alle vier vergleichen](#retro-pixel-ui).

[World Pixel UI Bundle · USD 9](https://dlate-1201.itch.io/world-pixel-ui-bundle?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=bundle). Enthält alle acht Packs plus Hanji und Dancheong.

[Bundle auf Gumroad](https://reseorchai.gumroad.com/l/world-pixel-ui-bundle?utm_source=github&utm_medium=demo&utm_campaign=amber_crt&utm_content=bundle) · [Sieh dir die Maskottchen und das Inventar in Aktion an](README.de.md#world-pixel-ui-bundle)

Die folgenden Premium-Themes nutzen dasselbe 240 × 112 Menü in Godot 4.7.2. Jedes Theme enthält einen eigenen Panel-Hintergrund. Abgedunkelte Steuerelemente sind deaktiviert.

Kopiere bei einem Premium-Theme den gesamten Ordner aus `godot/` in dein Projektverzeichnis. Verwende ein Panel hinter den Steuerelementen, um die Lesbarkeit des Textes auf hellen Farbpaletten zu gewährleisten.

[Buttons und Cursor](PARTS.de.md) · [Preise vergleichen](README.md#compare-prices) · [RPG Maker Skins](RPG-MAKER.de.md) · [Alle Samples](README.de.md)

[Retro Pixel UI](#retro-pixel-ui) · [Korean Dancheong](#korean-dancheong) · [Age of Sail](#age-of-sail) · [India Festival](#india-festival) · [China Festival](#china-festival) · [Wafu Teahouse](#wafu-teahouse) · [Thai Night Market](#thai-night-market) · [Indonesia Pasar Malam](#indonesia-pasar-malam) · [Día de Muertos](#día-de-muertos)

## Retro Pixel UI

[Kostenlose Amber-Demo](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.1.0/amber-godot-project.zip) · [Komplettes Paket · $3.00 Winter-Sale auf itch.io](https://dlate-1201.itch.io/retro-pixel-ui?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=retro-pixel-ui)

Installieren unter `res://retro_ui/`.

| **Amber CRT** · amber.tres | **Fantasy** · fantasy.tres |
|:--|:--|
| [![Amber CRT in Godot](previews/compare/godot/retro-amber.png)](previews/compare/godot/retro-amber.png) | [![Fantasy in Godot](previews/compare/godot/retro-fantasy.png)](previews/compare/godot/retro-fantasy.png) |

| **Green Terminal** · `green.tres` | **Ice LCD** · `ice.tres` |
|:--|:--|
| [![Green Terminal in Godot](previews/compare/godot/retro-green.png)](previews/compare/godot/retro-green.png) | [![Ice LCD in Godot](previews/compare/godot/retro-ice.png)](previews/compare/godot/retro-ice.png) |

## Korean Dancheong

Exklusiv im Bundle · [World Pixel UI Bundle · USD 9](https://dlate-1201.itch.io/world-pixel-ui-bundle?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=world-pixel-ui-bundle) · [Gumroad](https://reseorchai.gumroad.com/l/world-pixel-ui-bundle?utm_source=github&utm_medium=readme&utm_campaign=world_pixel_ui) · [Maskottchen und Inventar in Aktion ansehen](README.de.md#world-pixel-ui-bundle)

Installieren unter `res://korea_bonus/`.

| **Dancheong** · `dancheong.tres` | **Hanji** · `hanji.tres` |
|:--|:--|
| [![Dancheong in Godot](previews/compare/godot/korea-dancheong.png)](previews/compare/godot/korea-dancheong.png) | [![Hanji in Godot](previews/compare/godot/korea-hanji.png)](previews/compare/godot/korea-hanji.png) |

## Zeitalter der Segelschiffe

[Kostenlose PNG-Probe](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/age-of-sail-pixel-ui-free-sample.zip) · [Komplettes Paket · $3.00 Winter-Sale auf itch.io](https://dlate-1201.itch.io/age-of-sail-pixel-ui?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=age-of-sail-pixel-ui)

Installieren unter `res://sail_ui/`.

| **Brass** · `brass.tres` | **Chart** · `chart.tres` |
|:--|:--|
| [![Brass in Godot](previews/compare/godot/sail-brass.png)](previews/compare/godot/sail-brass.png) | [![Chart in Godot](previews/compare/godot/sail-chart.png)](previews/compare/godot/sail-chart.png) |

| **Storm** · `storm.tres` | **Tropic** · `tropic.tres` |
|:--|:--|
| [![Storm in Godot](previews/compare/godot/sail-storm.png)](previews/compare/godot/sail-storm.png) | [![Tropic in Godot](previews/compare/godot/sail-tropic.png)](previews/compare/godot/sail-tropic.png) |

## Indisches Festival

[Kostenlose PNG-Probe](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/india-festival-pixel-ui-free-sample.zip) · [Komplettes Paket · $3.00 Winter auf itch.io](https://dlate-1201.itch.io/india-festival-pixel-ui?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=india-festival-pixel-ui)

Installieren unter `res://india_ui/`.

| **Ganesh Chaturthi** · `chaturthi.tres` | **Diwali** · `diwali.tres` |
|:--|:--|
| [![Ganesh Chaturthi in Godot](previews/compare/godot/india-chaturthi.png)](previews/compare/godot/india-chaturthi.png) | [![Diwali in Godot](previews/compare/godot/india-diwali.png)](previews/compare/godot/india-diwali.png) |

| **Holi** · `holi.tres` | **Tempel** · `temple.tres` |
|:--|:--|
| [![Holi in Godot](previews/compare/godot/india-holi.png)](previews/compare/godot/india-holi.png) | [![Tempel in Godot](previews/compare/godot/india-temple.png)](previews/compare/godot/india-temple.png) |

## China-Festival

[Kostenlose PNG-Probe](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/china-festival-pixel-ui-free-sample.zip) · [Vollständiges Paket · $3.00 Winter auf itch.io](https://dlate-1201.itch.io/china-festival-pixel-ui?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=china-festival-pixel-ui)

Installieren unter `res://china_ui/`.

| **Ink Wash** · `inkwash.tres` | **Jade** · `jade.tres` |
|:--|:--|
| [![Ink Wash in Godot](previews/compare/godot/china-inkwash.png)](previews/compare/godot/china-inkwash.png) | [![Jade in Godot](previews/compare/godot/china-jade.png)](previews/compare/godot/china-jade.png) |

| **Lack** · `lacquer.tres` | **Porzellan** · `porcelain.tres` |
|:--|:--|
| [![Lack in Godot](previews/compare/godot/china-lacquer.png)](previews/compare/godot/china-lacquer.png) | [![Porzellan in Godot](previews/compare/godot/china-porcelain.png)](previews/compare/godot/china-porcelain.png) |

## Wafu Teahouse

[Kostenlose PNG-Probe](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/wafu-teahouse-ui-free-sample.zip) · [Komplettpaket · $3.00 Winter-Sale auf itch.io](https://dlate-1201.itch.io/wafu-teahouse-ui?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=wafu-teahouse-ui) · [¥500 auf BOOTH](https://booth.pm/ja/items/9376337)

Installieren unter `res://wafu_ui/`.

| **Ai** · `ai.tres` | **Sakura** · `sakura.tres` |
|:--|:--|
| [![Ai in Godot](previews/compare/godot/wafu-ai.png)](previews/compare/godot/wafu-ai.png) | [![Sakura in Godot](previews/compare/godot/wafu-sakura.png)](previews/compare/godot/wafu-sakura.png) |

| **Shu** · `shu.tres` | **Sumi** · `sumi.tres` |
|:--|:--|
| [![Shu in Godot](previews/compare/godot/wafu-shu.png)](previews/compare/godot/wafu-shu.png) | [![Sumi in Godot](previews/compare/godot/wafu-sumi.png)](previews/compare/godot/wafu-sumi.png) |

## Thai Night Market

[Kostenlose PNG-Probe](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/thai-night-market-ui-free-sample.zip) · [Vollständiges Pack · $6 auf Gumroad](https://reseorchai.gumroad.com/l/thai-night-market-ui?utm_source=github&utm_medium=godot&utm_campaign=thai_night_market&utm_content=thai-night-market-ui)

Installieren unter `res://thai_ui/`.

| **Floating Market** · `floating_market.tres` | **Jasmine Leaf** · `jasmine_leaf.tres` |
|:--|:--|
| [![Floating Market in Godot](previews/compare/godot/thai-floating_market.png)](previews/compare/godot/thai-floating_market.png) | [![Jasmine Leaf in Godot](previews/compare/godot/thai-jasmine_leaf.png)](previews/compare/godot/thai-jasmine_leaf.png) |

| **Nachtmarkt** · `night_market.tres` | **Songkran** · `songkran.tres` |
|:--|:--|
| [![Nachtmarkt in Godot](previews/compare/godot/thai-night_market.png)](previews/compare/godot/thai-night_market.png) | [![Songkran in Godot](previews/compare/godot/thai-songkran.png)](previews/compare/godot/thai-songkran.png) |

## Indonesischer Nachtmarkt

[<img src="previews/runtime/Pip-four-palettes.gif" width="315" alt="Unter Lichterketten winkt eine Schildkröte neben einem Satay-Spieß. Der Cursor springt zu einem Kuchen und dann zu einem grünen Paket. Der Laden wechselt von Blau über Türkis zu Grün zu Rot. Pip nimmt einen Bissen, ein Herz erscheint und Pip springt.">](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/previews/runtime/Pip-four-palettes.mp4)

**Pip holt sich einen Snack** · [Alle vier Paletten in 4 Sekunden ansehen](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/previews/runtime/Pip-four-palettes.mp4)

In Godot aufgesetzt mit den Art-Assets und Themes des Paid-Packs. Eigene Shop-Logik erforderlich.

[Kostenlose PNG-Probe](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/indonesia-pasar-malam-ui-free-sample.zip) · [Komplettes Pack · $3.00 Winter-Sale auf itch.io](https://dlate-1201.itch.io/indonesia-pasar-malam-ui?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=indonesia-pasar-malam-ui)

Installieren unter `res://indo_ui/.`

| **Pantai** · `pantai.tres` | **Pasar Malam** · `pasar_malam.tres` |
|:--|:--|
| [![Pantai in Godot](previews/compare/godot/indonesia-pantai.png)](previews/compare/godot/indonesia-pantai.png) | [![Pasar Malam in Godot](previews/compare/godot/indonesia-pasar_malam.png)](previews/compare/godot/indonesia-pasar_malam.png) |

| **Rempah** · `rempah.tres` | **Sawah** · `sawah.tres` |
|:--|:--|
| [![Rempah in Godot](previews/compare/godot/indonesia-rempah.png)](previews/compare/godot/indonesia-rempah.png) | [![Sawah in Godot](previews/compare/godot/indonesia-sawah.png)](previews/compare/godot/indonesia-sawah.png) |

## Día de Muertos

[Kostenlose PNG-Probe](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/dia-de-muertos-pixel-ui-free-sample.zip) · [Vollständiges Paket · $6 auf Gumroad](https://reseorchai.gumroad.com/l/dia-de-muertos-pixel-ui?utm_source=github&utm_medium=godot&utm_campaign=dia_de_muertos&utm_content=dia-de-muertos-pixel-ui)

Installieren unter `res://muertos_ui/`.

| **Cempasúchil** · `cempasuchil.tres` | **Papel** · `papel.tres` |
|:--|:--|
| [![Cempasúchil in Godot](previews/compare/godot/muertos-cempasuchil.png)](previews/compare/godot/muertos-cempasuchil.png) | [![Papel in Godot](previews/compare/godot/muertos-papel.png)](previews/compare/godot/muertos-papel.png) |

| **Plata** · `plata.tres` | **Vela** · `vela.tres` |
|:--|:--|
| [![Plata in Godot](previews/compare/godot/muertos-plata.png)](previews/compare/godot/muertos-plata.png) | [![Vela in Godot](previews/compare/godot/muertos-vela.png)](previews/compare/godot/muertos-vela.png) |

[World Pixel UI Bundle · USD 9](https://dlate-1201.itch.io/world-pixel-ui-bundle?utm_source=github&utm_medium=godot&utm_campaign=pixel_winter_1219&utm_content=world-pixel-ui-bundle) · [Gumroad](https://reseorchai.gumroad.com/l/world-pixel-ui-bundle?utm_source=github&utm_medium=readme&utm_campaign=world_pixel_ui) · [Maskottchen und Inventar in Aktion ansehen](README.de.md#world-pixel-ui-bundle) · [Kostenlose Samples und Lizenzen](README.md#files-and-licence) · [Dateiverzeichnis](compare.json)

Die Vergleichstabellen zeigen die kostenpflichtigen Editionen. Jedes Pack hat eine eigene Lizenz. India, China und Día de Muertos enthalten zusätzliche Bestimmungen zur respektvollen Nutzung. Die Guides enthalten nur Vorschau-Material.
