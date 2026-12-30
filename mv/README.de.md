# Halte Laternen rund in RPG Maker MV

[<img src="../showcase/seo-gyeongmin.png" width="64" height="64" alt="Seo Gyeongmin">](https://www.youtube.com/watch?v=vmly34p7kMA&t=42s) **Seo Gyeongmin (서경민)** · [ReSeorch.AI](https://reseorch-ai.com/en/) · Hardcoal Games

Die Winter-Preise auf itch.io enden am 5. Januar 2027 um 15:00 UTC. Einzelne Packs kehren zu $6 zurück.

[![Die gleichen drei Window-Skins in 15 Breiten. Stock MV dehnt jedes Ornament in der oberen Reihe. Window Fit wiederholt sie in der unteren Reihe.](Window-widths-MV.gif)](https://reseorch-ai.com/window-fit/)

Stock MV befindet sich oben. Window Fit befindet sich unten. Beide Reihen verwenden dasselbe PNG, dieselbe Fenstergröße und dieselben Icons. Achte auf die orangefarbenen Laternen, wenn das Menü geöffnet wird.

[**Hol dir das kostenlose MV Kit**](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/Window-Fit-MV.zip) · [Teste vier Skins direkt im Browser](https://reseorch-ai.com/window-fit/) · [Schau dir das sechssekündige MP4 an](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/mv/Window-widths-MV.mp4)

[Pressekit mit Video, Original-Screenshots und Bildunterschriften](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/tree/main/mv/press#window-fit-for-rpg-maker-mv)

## Warum sich der Rahmen dehnt

Die beiden Ecken beanspruchen jeweils 24 Pixel. Bei einer Breite von 96 Pixeln passt der Mittelstreifen exakt. Bei 336 Pixeln muss derselbe 48-Pixel-Streifen jedoch 288 Pixel füllen. MV dehnt ihn sechsfach. Window Fit wiederholt ganze Ornamente und lässt die Lücken zur Schiene offen.

Wir haben jede Zeile separat in der MV 1.6.1 Community Runtime erfasst. Die Demo durchläuft 15 verschiedene Breiten pro Skin. Je nach verfügbarem Platz werden Icon-Paare hinzugefügt oder entfernt. Das Demo-Layout und die Größenänderung sind unabhängig vom Plugin.

**Thai Night bei 96 Pixeln.** Das Plugin spiegelt die gelbe Laterne auf der rechten Seite selbst bei dieser Breite. Dies ist eine Ausnahme zur 96-Pixel-Anmerkung in der Hilfe des v1.1.0 Plugins. Pasar Malam und Cempasúchil entsprechen dem MV-Standard bei 96 × 96.

## Probiere die drei kostenlosen Skins aus

Speichere ein PNG als `img/system/Window.png` in einer Testkopie deines Projekts. Die PNGs funktionieren in MV und MZ. Das Plugin läuft nur in MV.

| Kostenloses Window.png | Optionales Pack |
|---|---|
| [Pasar Malam](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/samples/indonesia-pasar-malam-ui/img/system/Window.png) | [Indonesia Pasar Malam · $3.00 winter](https://dlate-1201.itch.io/indonesia-pasar-malam-ui?utm_source=github&utm_medium=mv&utm_campaign=pixel_winter_1219&utm_content=widths) |
| [Cempasúchil](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/samples/dia-de-muertos-pixel-ui/img/system/Window.png) | [Día de Muertos · $6 auf Gumroad](https://reseorchai.gumroad.com/l/dia-de-muertos-pixel-ui?utm_source=github&utm_medium=mv&utm_campaign=dia_de_muertos&utm_content=widths) |
| [Night Market](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/samples/thai-night-market-ui/img/system/Window.png) | [Thai Night Market · $6 auf Gumroad](https://reseorchai.gumroad.com/l/thai-night-market-ui?utm_source=github&utm_medium=mv&utm_campaign=thai_night_market&utm_content=widths) |

Alle drei Packs sind bereits im [World Pixel UI](https://dlate-1201.itch.io/world-pixel-ui-bundle?utm_source=github&utm_medium=mv&utm_campaign=pixel_winter_1219&utm_content=widths_bundle) enthalten. Wenn du das Bundle besitzt, verwende Part 2, die Dateien 05, 06 und 08.

## Ein komplettes Inventar vergleichen

| MV mit dem Original-Skin | Gleicher Skin im Window-Fit |
|---|---|
| [![Lange Streifen entlang des Inventar-Rands in Stock MV](Lanterns-stock.png)](Lanterns-stock.png) | [![Eine Reihe einzelner Papierlaternen über denselben Items](Lanterns-fit.png)](Lanterns-fit.png) |

Unser 720-Pixel-Inventar hat einen 48-Pixel-Streifen auf 672 Pixel gestreckt. Dadurch wurde jede Laterne vierzehnmal so breit. Window Fit wiederholt ganze Ornamente über die Lücke hinweg und hält die Ecken an ihrem Platz. Beide Bilder verwenden exakt dieselbe `Window.png`.

[ZIP-Mirror](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/mv/Window-Fit-MV.zip) · [9,6s Clip ansehen](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/mv/Seven-Windows-MV.mp4) · [Plugin lesen](HardcoalWindowFit.js)

## Teste es mit deinem eigenen Inventar

1. Sichere die Datei `img/system/Window.png` deines Projekts. Kopiere `Skins/pasar-malam/Window.png` in den Ordner `img/system/` deines Projekts. Starte den Playtest neu und öffne das Inventar.
2. Kopiere `js/plugins/HardcoalWindowFit.js` in den Ordner `js/plugins/` deines Projekts. Füge **HardcoalWindowFit** im Plugin-Manager hinzu, aktiviere es, speichere und starte den Playtest neu.
3. Öffne dasselbe Inventar. Deaktiviere das Plugin, um zum Standard-Look zurückzukehren.

Der kostenlose Download enthält sieben Skins, 100 Icons und das optionale MV-Plugin. **Behalte deine vorhandene IconSet.png**, falls du bereits Items in deinem Spiel hast. [So fügst du Icons hinzu, ohne die IDs zu verschieben](../ICONSET.de.md).

## Sieben Skins in einer Szene

[![Ein Inventar und die Auswahl eines Papageis, gezeigt mit sieben Fenster-Skins](Seven-Windows-MV.gif)](Seven-Windows-MV.mp4)

Der Papagei ist Icon 15 auf dem enthaltenen Sheet. Diese Szene wurde in der RPG Maker MV 1.6.1 Community Runtime aufgenommen. Die Demo verwendet die separate Galmuri11 Schriftart, ein individuelles Inventar-Layout, Dialoge und einen gescripteten Cursor. Diese Elemente dienen lediglich der Vorschau.

| Skin | Was sich ändert |
|---|---|
| Pasar Malam | Die Lichterkette wiederholt sich in ihrer Originalgröße. |
| [Thai Night](Night-stock.png) | [Die Laternen behalten ihre Form bei.](Night-fit.png) |
| [Cempasúchil](Marigold-stock.png) | [Ganze Wimpelketten säumen den oberen Rand.](Marigold-fit.png) |
| [Chart](Chart-stock.png) und Sumi | [Opakes Papier mit dunkler Tinte und ohne Textumrandung.](Chart-fit.png) |
| Jade und Green Terminal | MV zeichnet die Originalgrafik wie gewohnt. |

**Fit Ornaments** und **Paper Look** können unabhängig voneinander deaktiviert werden. Beide sind standardmäßig aktiviert. Verwenden Sie die Original-Sheets. Das Bearbeiten der opaken Pixel kann die Erkennung beeinträchtigen. Rahmen, die in einer Dimension kleiner als 72 Pixel sind, behalten das Standard-Rendering von MV bei. Bei schmalen Menüs lässt Sawah das obere Banner unter 80 px weg. Rempah und Songkran behalten die Standard-Oberkante unter 76 px bei. Das Plugin ist nur für MV geeignet. [Laden Sie nur die sieben PNG-Skins für MV oder MZ herunter](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.6.0/seven-window-skins.zip).

Führen Sie das Spiel in einem MV-Playtest oder über einen Webserver aus. Das Öffnen einer lokalen HTML-Datei kann das Auslesen der Pixel blockieren. Das Plugin vergleicht vollständig opake Pixel; Änderungen an rein transluzenten Pixeln können daher weiterhin zu Übereinstimmungen führen. Wenn ein anderes Plugin die Opazität eines Paper-Windows auf 255 setzt, kann das Wechseln der Skins diese auf 192 zurücksetzen. Deaktivieren Sie Paper Look, um diesem Plugin die Verwaltung der Opazität zu überlassen.

## Sie besitzen bereits ein Pack?

Verwenden Sie die bereits vorhandene Window.png. Sichern Sie Ihr altes Plugin und ersetzen Sie js/plugins/HardcoalWindowFit.js durch die Datei aus diesem ZIP. Behalten Sie einen einzelnen Eintrag im Plugin Manager bei und starten Sie den Playtest neu. Ihre vorhandenen Icons und die Palette bleiben unverändert.

Version 1.1 unterstützt diese neun zusätzlichen MV-Rahmen. Die Grafiken sind in den Packs enthalten. Kein zusätzlicher Kauf erforderlich, wenn Sie das World Pixel UI Bundle besitzen.

| Pack in Teil 2 | Weitere von Fit Ornaments unterstützte Paletten |
|---|---|
| 05 · Thai Night Market | Floating Market, Jasmine Leaf, Songkran |
| 06 · Indonesia Pasar Malam | Pantai, Rempah, Sawah |
| 08 · Día de Muertos | Papel, Plata, Vela |

[Sieh dir die angepassten Inventare an und vergleiche die Packs](https://reseorch-ai.com/window-fit/#palettes). Der kostenlose Download enthält weiterhin sieben Skins und 100 Icons.

## Weitere Paletten für dasselbe Inventar

Pasar Malam ist kostenlos. [Sieh dir die Pantai, Rempah und Sawah Fenster an](../RPG-MAKER.md#indonesia-pasar-malam) im [Indonesia pack ($3.00 winter)](https://dlate-1201.itch.io/indonesia-pasar-malam-ui?utm_source=github&utm_medium=mv&utm_campaign=pixel_winter_1219&utm_content=indonesia-pasar-malam-ui). Das World Pixel UI enthält dieses Pack ebenfalls. Window Fit 1.1 passt auch perfekt auf die Ränder dieser drei Paletten.

Chart ist kostenlos. Brass, Storm und Tropic nutzen den Standard MV Renderer. [Vergleiche Brass, Storm und Tropic im selben Inventar](../RPG-MAKER.md#age-of-sail). Das [Age of Sail Pack auf itch.io](https://dlate-1201.itch.io/age-of-sail-pixel-ui?utm_source=github&utm_medium=mv&utm_campaign=pixel_winter_1219&utm_content=age-of-sail-pixel-ui) enthält alle vier für $3.00 während des Winter Sales (normalerweise $6). Wenn du das World Pixel UI besitzt, suche nach der Datei 07 in Part 2. Du hast es bereits.

Die kostenlosen Bilder stehen unter [CC BY 4.0](../LICENSE.md). Sie dürfen diese nutzen, verändern und teilen, auch kommerziell, mit diesem Credit: "Pixel UI by Gyeongmin Seo (Hardcoal Games), CC BY 4.0". Jeder Ordner enthält die entsprechende Lizenz. Siehe den [Plugin-Header](HardcoalWindowFit.js) für die Nutzungsbedingungen des Codes.

[Kit-Inhalt und Prüfsumme](kit.json) · [Details zur Aufnahme](media.json)
