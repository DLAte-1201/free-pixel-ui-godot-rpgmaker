# Kostenlose Pixel-Hotbars für Godot 4

[English](HOTBAR.md) · Deutsch · [Español](HOTBAR.es.md) · [Bahasa Indonesia](HOTBAR.id.md) · [日本語](HOTBAR.ja.md) · [Português (Brasil)](HOTBAR.pt-BR.md) · [ไทย](HOTBAR.th.md) · [简体中文](HOTBAR.zh-Hans.md)

[![Sechs Inventar-Slots in Godot. Die Auswahl wandert über Schiffsvorräte, einen thailändischen Nachtmarkt, ein japanisches Teehaus und ein Retro-Menü.](previews/runtime/godot-hotbars.gif)](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.5.0/pixel-hotbars-godot.zip)

**[Die vier Godot-Szenen herunterladen](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.5.0/pixel-hotbars-godot.zip)** · [Leiste online bearbeiten](https://agents.reseorch-ai.com/pixel-hotbar) · [Offline-Auswahl](#make-your-own-bar) · [Alle 100 durchsuchen](ICONS.de.md)

Entpacke das Projekt, importiere `project.godot` und drücke **F5**. Klicke einen Slot an, bewege dich mit den Pfeiltasten und drücke Space oder Enter. Der goldene Rahmen markiert deine Auswahl. Dein Spiel entscheidet, was ein ausgewähltes Item bewirkt.

## Eine Hotbar in deinem Spiel nutzen

Kopiere einen Ordner aus `ui/panels/` in dein Godot-Projekt. Öffne die `Hotbar.tscn` oder füge sie als Kindknoten eines Controls hinzu. Jede Leiste mit sechs Slots ist 464 × 86 Pixel groß. Lasse den Ordner `icons` daneben liegen. Jeder Slot ist ein nativer Button. Verbinde sein `pressed`-Signal mit deiner eigenen Item-Logik.

| Ordner | Sechs kostenlose Icons | Optionales Komplettpaket |
|---|---|---|
| sail · [Edit](https://agents.reseorch-ai.com/pixel-hotbar#23,14,17,15,22,24) | Großsegler, Kompass, Seekarte, Papagei, Fernrohr, Schatztruhe | [Age of Sail](https://dlate-1201.itch.io/age-of-sail-pixel-ui?utm_source=github&utm_medium=demo&utm_campaign=pixel_hotbars) |
| thai · [Edit](https://agents.reseorch-ai.com/pixel-hotbar#48,42,40,43,37,47) | Tuk-Tuk, Mango Sticky Rice, Elefant, Korb, Boot-Nudeln, Eistee | [Thai Night Market](https://reseorchai.gumroad.com/l/thai-night-market-ui?utm_source=github&utm_medium=demo&utm_campaign=pixel_hotbars) |
| wafu · [Edit](https://agents.reseorch-ai.com/pixel-hotbar#8,2,5,6,12,3) | Papierlaterne, Bento, Koi, Winkekatze, Teekanne, Dango | [Wafu Teahouse](https://dlate-1201.itch.io/wafu-teahouse-ui?utm_source=github&utm_medium=demo&utm_campaign=pixel_hotbars) |
| retro · [Edit](https://agents.reseorch-ai.com/pixel-hotbar#89,91,93,96,97,100) | Tasche, Buch, Chat, Uhr, Münze, Flagge | [Retro Pixel UI](https://dlate-1201.itch.io/retro-pixel-ui?utm_source=github&utm_medium=demo&utm_campaign=pixel_hotbars) |

Das Beispielprojekt läuft ohne Plugins oder Skripte. Wir haben die 24 Auswahlen in Godot 4.7.2 aufgenommen und die Schleife für diese Seite zeitlich abgestimmt.

<a id="make-your-own-bar"></a>

## Eigene Leiste erstellen

[Baue eine Hotbar direkt im Browser](https://agents.reseorch-ai.com/pixel-hotbar). Wähle einen Slot, tippe auf ein Icon und exportiere eine ZIP-Datei. Kopiere den Ordner PixelHotbar in dein Godot 4.3+-Projekt. Er enthält die Szene, die gewählten PNGs und deren Lizenzen. Der Browser erstellt die Datei auf deinem Gerät. Kein Login oder Upload nötig.

**[Offline-Picker herunterladen](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.5.0/pixel-ui-icons.zip)** mit den 100 kostenlosen Original-PNGs und ihren Lizenzen. Entpacke das Archiv, öffne den Ordner `pixel-ui-icons` und führe diese Befehle mit Python 3.10 oder neuer aus. Keine Python-Pakete, kein Spielkonto und kein Online-Dienst erforderlich.

```sh
python scripts/pick.py --list
python scripts/pick.py --theme sail "tall ship" compass "sea chart" parrot spyglass "treasure chest" --godot --out harbor
```

Der zweite Befehl erstellt die Leiste, die im Clip zuerst gezeigt wird. Nutze ein bis acht Slots. Der Zielordner muss neu sein. Lasse `--godot` weg, um nur die PNGs, Lizenzen und einen JSON-Index zu exportieren. Jedes Original-PNG behält seine Auflösung von 16 × 16 oder 32 × 32.

Für **RPG Maker MV und MZ** lies `sheet_id` in `selection.json` aus. Die harbor-Leiste nutzt die IDs **23, 14, 17, 15, 22, 24** auf unserem [kostenlosen Sheet](ICONSET.de.md). Verwende die neuen IDs, wenn du sie an ein anderes Sheet anhängst.

## Enthält das Paket einen Wal?

```sh
python scripts/pick.py --theme sail --show-packs whale
```

Der Wal ist eines von 48 Icons im [Age of Sail-Paket (regulär US$6)](https://dlate-1201.itch.io/age-of-sail-pixel-ui?utm_source=github&utm_medium=example&utm_campaign=pixel_hotbars). Die 12 kostenlosen maritimen Icons umfassen Schiff und Papagei. Das vollständige Paket ist außerdem in Teil 2 des [World Pixel UI Bundle](https://dlate-1201.itch.io/world-pixel-ui-bundle?utm_source=github&utm_medium=example&utm_campaign=pixel_hotbars) als Datei 07 enthalten. Kaufe es nur einmal.

Besitzt du das Paket bereits? Gib deine Original-ZIP lokal an und ersetze den Pfad in diesem Befehl.

```sh
python scripts/pick.py --theme sail compass whale parrot --owned "age-of-sail-pixel-ui-4-palettes.zip" --godot --out wharf
```

Der Picker erkennt die einzelnen Originalpakete, das Komplett-Bundle und dessen zwei ZIP-Teile anhand der Prüfsumme. Wiederhole `--owned` für mehrere Dateien. Neuere oder neu gepackte Archive werden möglicherweise nicht erkannt. Kostenlose Dateien haben Vorrang. Für die zusätzlichen Optionen nutzt der Picker eine Palette pro Paket. Der öffentliche Download enthält keine kostenpflichtigen Icons.

## Mit einem Assistenten nutzen

Der [Agent Skill](skills/pixel-ui-icons/SKILL.md) verwendet denselben Offline-Picker. Nutze in deinem Projektordner die [skills CLI](https://skills.sh/docs), um den Picker, 100 Icons und ihre Lizenzen in einem einzigen 97-KB-Archiv abzurufen.

```sh
npx skills add https://agents.reseorch-ai.com --skill pixel-ui-icons
```

[Archiv-Digest prüfen](https://agents.reseorch-ai.com/.well-known/agent-skills/index.json) · [Vier Inventare vergleichen](showcase/README.md)

Für eine GitHub-Installation verwende `npx skills add DLAte-1201/free-pixel-ui-godot-rpgmaker --skill pixel-ui-icons`. Beide Quellen liefern dieselben Dateien.

> Use $pixel-ui-icons to make a six-slot Godot hotbar with a tall ship, compass, sea chart, parrot, spyglass and treasure chest. Use free nautical art, keep this order and put the result in a new folder.

Der Picker sendet weder Dateinamen noch Suchbegriffe irgendwohin. Die Installation über die CLI nutzt das Netzwerk. Optionale Store-Links enthalten ein Kampagnen-Tag.

ReSeorch.AI verkauft die Komplettpakete. Szenen, Tools und Grafiken wurden mit KI-Unterstützung erstellt. Die kostenlosen Bilder stehen unter [CC BY 4.0](LICENSE.md). Sie dürfen diese nutzen, verändern und teilen, auch kommerziell, mit diesem Credit: "Pixel UI by Gyeongmin Seo (Hardcoal Games), CC BY 4.0". Die Originalhinweise in jedem Ordner gelten für die Grafiken.
