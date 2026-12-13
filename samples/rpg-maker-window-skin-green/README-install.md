# Retro Pixel UI for Maker

Use the section for your download. Back up existing system images first.
Keep the filenames, capitalization, transparency and native pixel sizes.
RPG Maker MZ and MV need no plugin.

## Windows in RPG Maker MZ and MV

1. Open `window-skins` and choose one palette. The free pack includes green only.
2. Copy its `MZ_MV/img/system/Window.png` into your project's `img/system/`,
   replacing Window.png. Restart playtest. Use neutral window tone (0, 0, 0)
   to see the original colors.
3. Try a menu and a message with a page break. The selection, scroll arrows,
   pause animation and text colors all come from that single sheet.

The previews use Galmuri11 at 2x. Installing the skin keeps your game's font.
Preview PNGs are for reference only.

## WOLF RPG Editor (four-palette pack)

Copy one palette's WOLF folder into your project as `Data/RetroUI/` so
`Data/RetroUI/pause.png` is a file. In System Database, type 10, select
the following images and set the pattern counts for the two animations.

| Entry | File under Data/RetroUI | Patterns | Frame |
|---|---|---:|---|
| 0 Message wait | pause.png | 4 vertical | 24 x 24 |
| 1 Choice background | choice_window.png | 1 static | 36 x 36 |
| 2 Choice pointer | choice_cursor.png | 4 vertical | 20 x 24 |

For a picture-based message box, select `RetroUI/message_window.png` in the
Picture command's simple window mode. The 48 x 48 image has nine 16px parts.
Allow at least 32px in each direction, or 24px for the 12px choice parts.
Test a Show Choices event and a message that waits for input.

## Icons in RPG Maker MZ and MV (icon pack)

Choose one sheet in `iconset/MZ_MV/img/system/`. Copy the fantasy IconSet.png
or copy IconSet_amber.png and rename the copy to IconSet.png. The destination
in both engines is `img/system/IconSet.png`. Restart the editor and select
icons in the database using `iconset/INDEX.md`. ID 0 is blank. IDs 1–48
are the new icons. Both colors use the same IDs.

Replacing the sheet changes existing references and removes higher IDs.
To preserve stock icons, extend the old 512px-wide canvas downward by 128px
and paste the entire new sheet below the old one without scaling. Add
16 times the original row count to each listed ID. For example, after
20 original rows the first new icon is 321.

For loose files, `iconset/strips/fantasy/` and `iconset/strips/amber/`
contain both sizes. The last number in each filename is the pixel width.

