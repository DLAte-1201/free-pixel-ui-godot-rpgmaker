# Contributing

Thank you for wanting to help. Small, finished changes are the easiest to accept. For anything large, open an issue first so you do not draw or write something we cannot take.

## What the licence means for you

The free samples under `samples/` are licensed under [CC BY 4.0](LICENSE.md), except their `previews/` folders and the bundled fonts. You can use, change and share the files, also in your own asset pack, with this credit: "Pixel UI by Gyeongmin Seo (Hardcoal Games), CC BY 4.0".

- A fork is fine, and so is another repository with our sample files in it, if the credit stands beside them.
- The files of our paid packs are not in this repository and keep their own terms.
- An extended or recoloured version of our samples is welcome as a pull request here.

[GitHub's terms](https://docs.github.com/en/site-policy/github-terms/github-terms-of-service#6-contributions-under-repository-license) apply: what you add to the samples is licensed on the same terms, CC BY 4.0, and we name you as you ask. CC BY 4.0 also allows sale, by us and by everyone else.

## What we can take

- Setup guides for engines other than Godot and RPG Maker, using the PNGs already here
- New icons you drew yourself
- Fixes to the Godot sample, the Python tool and the RPG Maker MV plugin
- Corrections and missing translations of the pages

## What we cannot take

- Art you did not make, or art made from another game, pack or brand
- Files or palettes from our paid packs
- Fonts, unless they are under the SIL Open Font License and come with its text

## Icons

- PNG with transparency, 16 × 16 or 32 × 32 pixels, no blur and no half-transparent edges
- One file per icon, named in lower case with underscores, such as `treasure_chest.png`
- Tell us in the pull request that you drew it and how you would like to be named
- Leave `IconSet.png` and IDs 1 to 100 alone. Games already depend on those numbers

## Before you open a pull request

1. Keep one subject per pull request.
2. Say which engine and version you tested, and add a screenshot if anything visible changed.
3. Do not rebuild the ZIP files. Their checksums are recorded in `catalog.json`, and we update both together.

Questions are welcome as an issue.
