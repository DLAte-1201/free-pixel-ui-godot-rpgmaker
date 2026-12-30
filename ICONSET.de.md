# 100 kostenlose Icons für RPG Maker MV und MZ

[English](ICONSET.md) · Deutsch · [Español](ICONSET.es.md) · [Bahasa Indonesia](ICONSET.id.md) · [日本語](ICONSET.ja.md) · [Português (Brasil)](ICONSET.pt-BR.md) · [ไทย](ICONSET.th.md) · [简体中文](ICONSET.zh-Hans.md)

[<img src="showcase/seo-gyeongmin.png" width="64" height="64" alt="Seo Gyeongmin">](https://www.youtube.com/watch?v=vmly34p7kMA&t=42s) **Seo Gyeongmin (서경민)** · [ReSeorch.AI](https://reseorch-ai.com/en/) · Hardcoal Games

**Passende Menüs gesucht?** [Vergleiche die kostenlosen und kostenpflichtigen Paletten](README.md#world-pixel-ui-bundle) oder [sieh dir einzelne Komplettpakete an](ICONS.de.md).

[![Vier funktionierende Inventarmenüs mit verschiedenen Icons, Rahmen und Maskottchen ansehen](showcase/World-Pixel-UI.gif)](showcase/README.md)

[**Alle 100 Icons in einer ZIP herunterladen ↓**](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.2.0/100-free-rpg-maker-icons.zip) · [Sieben kostenlose Fenster-Skins](RPG-MAKER.de.md) · [Alle Beispiele durchsuchen](README.de.md)

Die ZIP enthält `IconSet.png`, einen CSV-Index und die Lizenzen für acht kostenlose Beispiele. Der erste Slot ist leer. Die IDs 1–100 enthalten jeweils ein anderes Icon. Die kostenlosen Bilder stehen unter [CC BY 4.0](LICENSE.md). Sie dürfen diese nutzen, verändern und teilen, auch kommerziell, mit diesem Credit: "Pixel UI by Gyeongmin Seo (Hardcoal Games), CC BY 4.0".

## Ein Bild finden

[Nach Name oder Sheet-ID suchen](https://agents.reseorch-ai.com/pixel-hotbar#23,14,17,15,22,24) im Browser. Probiere `23` für das Großsegler-Icon. **Export Godot scene** enthält die ausgewählten PNGs und Lizenzen. [Offline-Auswahl](HOTBAR.de.md#make-your-own-bar)

[**Wähle eines von 100 PNGs nach Bild**](ICONS.de.md) und speichere es in Originalgröße.

[**Alle 100 Icons mit Nummern ansehen**](pixel-icon-guide.pdf) · [Einseitiges PDF herunterladen](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/pixel-icon-guide.pdf)

Öffne das PDF in einem Reader und wähle ein Bild aus, um das Original-PNG herunterzuladen. Die indischen und Retro-Originale sind 16 × 16 groß. Die anderen sechs Sets sind 32 × 32. Jede Zeile verlinkt auf die Lizenz des jeweiligen Sets.

Für JSON-Ergebnisse suche nach [food](https://agents.reseorch-ai.com/api/products?q=food%20icons&max_usd=0), [Mexican sugar skull](https://agents.reseorch-ai.com/api/products?q=Mexican%20sugar%20skull&max_usd=0) oder [icon 32](https://agents.reseorch-ai.com/api/products?q=icon%2032&max_usd=0). Jeder Treffer in `icon_matches` enthält die Original-PNG-URL, Dateigröße, Prüfsumme, Lizenz und eigenständige Sheet-ID.

## Das Sheet verwenden

**Startest du mit einer leeren Datenbank?** Sichere `img/system/IconSet.png`, lege das neue Sheet dort ab und starte den Playtest neu. Du kannst das fertige Sheet ohne Installation verwenden.

**Nutzt du bereits Icons?** Behalte dein bestehendes Sheet. Speichere das [Python-Tool](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/join_icons.py) neben der ZIP. Verwende Python 3.10 oder neuer. Passe den ersten Pfad an dein Spiel an.

```sh
python -m pip install "Pillow>=9.1"
python join_icons.py --base "My Game/img/system/IconSet.png" 100-free-rpg-maker-icons.zip --out merged
```

## Icons hinzufügen, ohne bestehende IDs zu ändern

[Python-Tool herunterladen](https://raw.githubusercontent.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/main/join_icons.py) · [Quellcode lesen](join_icons.py)

Behalte die bereits zugewiesenen Bilder deiner Items. Das Tool liest deine aktuelle `IconSet.png`, fügt darunter neue Zeilen an und erstellt einen **neuen Ordner** mit dem kombinierten Sheet und einer ID-Zuordnung. Es läuft lokal. Dein Projekt bleibt unangetastet.

## 12 Icons kostenlos testen

Speichere [Wafu Teahouse](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/wafu-teahouse-ui-free-sample.zip) und `join_icons.py` im selben Ordner. Öffne dort ein Terminal. Verwende Python 3.10 oder neuer.

```sh
python -m pip install "Pillow>=9.1"
python join_icons.py --new wafu-teahouse-ui-free-sample.zip --out teahouse
```

Öffne `teahouse/IconSet.png`. Slot 0 bleibt leer und die IDs 1–12 enthalten die Icons. Nutze `--new` für einen Test oder ein leeres Spiel. Für ein bestehendes Projekt beginne mit `--base`.

## Die Icons deines Spiels behalten

Ändere den ersten Pfad auf das Sheet deines Projekts. Füge so viele Einzelpakete hinzu, wie du brauchst, in der gewünschten Reihenfolge.

```sh
python join_icons.py --base "My Game/img/system/IconSet.png" wafu-teahouse-ui-free-sample.zip age-of-sail-pixel-ui-free-sample.zip --out combined
```

Wenn dein Original-Sheet 20 Zeilen hat, behalten die IDs 0–319 ihre Bilder. Die beiden Beispiele fügen die IDs 320–343 hinzu.

1. Prüfe `combined/ids.csv` auf Quellnummer, Dateiname und neue ID. Bei einem Sheet ist die alte ID die Position auf diesem eingehenden Sheet.
2. Sichere das bestehende Sheet außerhalb deines Projekts. Teste die neue `IconSet.png` in einer Kopie des Ordners `img/system` deines Spiels.
3. Starte den Playtest neu. Prüfe ein bekanntes Item und weise dann einem Test-Item eine der neuen IDs zu.

### Sechs kostenlose ZIPs mit je 12 Icons

[Wafu Teahouse](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/wafu-teahouse-ui-free-sample.zip) · [Age of Sail](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/age-of-sail-pixel-ui-free-sample.zip) · [China Festival](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/china-festival-pixel-ui-free-sample.zip) · [Thai Night Market](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/thai-night-market-ui-free-sample.zip) · [Pasar Malam](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/indonesia-pasar-malam-ui-free-sample.zip) · [Día de Muertos](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker/releases/download/v1.0.0/dia-de-muertos-pixel-ui-free-sample.zip)

### Vollständige Sheets verwenden

Das [Retro Pixel Icon Set · $2](https://reseorchai.gumroad.com/l/maker-iconset-48?utm_source=github&utm_medium=guide&utm_campaign=iconset) enthält 48 Designs in Fantasy und Amber. Nutze die ZIP für Fantasy oder übergib die entpackte `IconSet_amber.png` für Amber. Du kannst auch beide zusammen übergeben.

Dasselbe Set ist auf [BOOTH für ¥250](https://booth.pm/ja/items/9376250) erhältlich. Die kostenlosen IDs 85–100 entsprechen exakt 16 Amber-Icons in anderer Reihenfolge. Wenn du nur diese 16 brauchst, hat sie das kostenlose Sheet bereits. Prüfe die Slot-IDs, bevor du ein bestehendes Sheet ersetzt.

```sh
python join_icons.py --base "My Game/img/system/IconSet.png" maker-iconset-48.zip --out retro
```

Ein vollständiges Sheet behält seine Abstände. Auf einer Basis mit 20 Zeilen landet das erste Design bei 321, weil das eingehende Sheet einen leeren Slot 0 hat. Nutze die Zuordnungsdatei, um zu sehen, wo jedes sichtbare Icon gelandet ist.

#### Eigenständige Sheet-IDs für die 16 gemeinsamen Icons

Die ID im kostenlosen Sheet ist der Slot auf der kostenlosen `IconSet.png`. Die Amber-ID ist der Slot auf der eigenständigen `IconSet_amber.png`. Keine davon ist die ID, nachdem `join_icons.py` Zeilen angefügt hat.

| ID im kostenlosen Sheet | Amber-ID | Icon |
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

## Dateiformate und Automatisierung

- Standardmäßige 512px breite Sheets mit 16 Spalten aus 32px-Quadraten. Das Tool begrenzt die Ausgabehöhe auf 8192px. Eigene Raster benötigen ein anderes Layout.
- Jede ZIP nutzt eine `IconSet.png` oder, falls nicht vorhanden, die PNGs in `sprites/icons/`. Entpacke äußere Bundles zuerst. Wähle eine einzelne PNG direkt, wenn eine ZIP mehrere Sheets enthält.
- Für lose Icons übergib einen Ordner mit 32×32- oder 16×16-PNGs. Dateien werden nach Namen sortiert geladen. Kleine Icons werden per Nearest-Neighbor vergrößert.
- Ersetze `--out combined` durch `--dry-run` für JSON auf stdout ohne Dateierstellung. Ein normaler Lauf speichert dieselbe Zuordnung in `ids.json`, inklusive Datei-Hashes für Basis und Ausgabe. Quellnummern starten bei 1. Leere Zellen haben keinen Eintrag.
- Jeder Lauf benötigt einen neuen Zielordner. Um die Auswahl zu ändern, führe das Tool erneut mit deiner ursprünglichen Basis aus. Das Tool prüft auf identische Gesamteingaben innerhalb eines Laufs. Es durchsucht keine frühere Zusammenführung nach Duplikaten.

Wir haben das Zeichnen der Icons in RPG Maker MV Pixel für Pixel für 64 bestehende Slots und alle 100 neuen Icons getestet. Ein separater Test umfasste 386 Erweiterungen aus gemischten Paketen. Für MZ prüfe, ob deine [IconSet.png](https://rpgmakerofficial.com/product/MZ_help-en/01_11_01.html) das obige Raster nutzt. Unser Laufzeittest deckte nur MV ab.

Behalte die Originallizenz für jedes Asset. Nutze die kombinierte Grafik in deinem Spiel gemäß diesen Bedingungen. Lade zusammengefügte Sheets mit eingeschränkten Assets nicht in öffentliche Repositories hoch.
