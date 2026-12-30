# Contributing

Thank you for wanting to help. Small, finished changes are the easiest to accept. For anything large, open an issue first so you do not draw or write something we cannot take.

## What the licence means for you

The files under `samples/` are free to use and change inside finished games, apps and videos, including commercial ones. They may not be sold, given away or uploaded again as assets, changed or unchanged. The full text is in [LICENSE.md](LICENSE.md).

- A GitHub fork made to prepare a pull request is fine.
- A fork or another repository published as its own asset pack with our files in it is not.
- An extended or recoloured version of our samples belongs in a pull request here.

[GitHub's terms](https://docs.github.com/en/site-policy/github-terms/github-terms-of-service#6-contributions-under-repository-license) apply: what you add is licensed on the same terms as the repository. Those terms do not allow resale as assets, so art you contribute stays in the free set. We would have to ask you separately before using it in a paid pack.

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
