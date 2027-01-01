# Changelog

All notable changes to Carl Sans. This project ships human-readable versions in the repo
(`v3.0.0`) and `Version 3.000` inside the font files.

## [3.0.0] — 2027-01-01

First public release.

**Typeface**
- Two styles: Regular (400, stroke radius 53) and Bold (700, stroke radius 65).
- 102 characters: printable ASCII (`U+0020`–`U+007E`), plus en dash, em dash, curly single and
  double quotes, and ellipsis.
- 1000 upm, cap height 620, x-height 465, ascender 780, descender −240.
- Glyph shapes are generated from code (`src/build_carl_sans.py`), not traced from a font binary.
- Redrawn `9` with a normal curved bowl.

**Packaging**
- WOFF2 (~15 kB) and WOFF (~18 kB) added for the web; TTF for desktop/design apps.
- Ready-made `css/carl-sans.css` with `@font-face` rules, `font-display: swap`, weights 400/700.
- Font metadata now carries the credit requirement in `name` IDs 0, 9, 11, 13 and 14 inside every
  file — so the attribution travels with the font itself.
- `fsType` corrected from **4** (print & preview only — blocked free web embedding) to **0**
  (installable), matching the licence promise.
- `head.created`/`head.modified` fixed (the internal files shipped a 1904-epoch timestamp);
  `head.fontRevision` set to 3.0; vendor ID `ASCY`.
- Interactive specimen / landing page (`index.html`) with embedded fonts, plus a printable
  specimen sheet.

**Legal**
- Released under the **Carl Sans Attribution License 1.0**: free for personal and commercial use,
  modification, embedding and redistribution; **credit to Ascy required**; reselling the font
  files themselves not permitted.

## Unreleased / planned

- Latin-1 accents (À–ÿ), `·`, `€`, `£`, `©`, `®`, `™`
- Kerning (`GPOS`/`kern`), ligatures
- Medium (500) / Black (900) weights, italic, variable `wght`
- `SS01` alternates (flat-topped `9`, chunky `a`)
