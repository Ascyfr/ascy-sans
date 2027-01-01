# Source analysis — what was in the source archive, and what shipped

This repo was assembled from a source archive (`Carl Sans` working files) plus a full audit of
every artifact in it. Notes on what the archive contained, what was fixed, and what was
deliberately **not** published.

## What the source archive contained

| File | Size | What it was | Shipped? |
| --- | --- | --- | --- |
| `output/CarlSans-Regular.ttf` | 38.8 kB | Built Regular | Yes — rebuilt, see fixes below |
| `output/CarlSans-Bold.ttf` | 39.2 kB | Built Bold | Yes — rebuilt |
| `output/CarlSans-Specimen.png` | 160 kB | Side-by-side comparison sheet against video stills | Replaced with a clean specimen sheet |
| `intermediate/build_carl_font.py` | 28.5 kB | The generator: every glyph as curve lists | Yes → `src/build_carl_sans.py` |
| `intermediate/crop_*.png`, `c1..c5_*.png` | 4–66 kB | Crops of stills from a YouTube video (reference only) | **No** — third-party video frames |
| `intermediate/frames/t_*.png` | 133–892 kB | Full frames from that video (reference only) | **No** — third-party video frames |

## Audit findings

1. **The generator is reproducible and byte-exact.** Re-running the source script untouched
   regenerated both TTFs with identical MD5 hashes (`6656fb93…` Regular, `8f190149…` Bold), so the
   script in `src/` is a true source of truth, not a stale leftover.
2. **`fsType` was `4` — "print & preview embedding only".** That flag is the font's own statement
   about what embedding is allowed, and 4 is the flag commercial foundries use to restrict web
   embedding. It directly contradicted the goal of "any developer can drop this on their site", so
   it's now `0` (installable embedding) in both weights.
3. **No credit information lived inside the font.** The `name` table only had family/style/full
   name/version. Name IDs `0` (copyright), `9` (designer), `11` (vendor URL), `13` (license
   description) and `14` (license URL) were empty — meaning a font file copied out of this repo
   carried no link back to Ascy. All five are now populated, so the credit travels inside the
   binary, and it shows up in OS font pickers and apps' "font info" dialogs.
4. **Timestamps were wrong.** `head.created`/`head.modified` were set to the 1904 epoch, which
   makes `fontTools` warn (`timestamp seems very low`) and can make some tools display 1904.
   Fixed to real build time in the generator; `head.fontRevision` is now `3.0`.
5. **`post` table was version 2.0** (full glyph names) — harmless but ~4 kB of dead weight;
   left as-is for maximum tool compatibility, the `.woff2` subset is 15 kB anyway.
6. **Missing tables, by design:** no `kern`/`GPOS` (so no kerning pairs — `AV`, `To`, `LT` sit at
   their default spacing), no `GSUB` (no ligatures/small caps), no `DSIG`. Fine for a chunky
   display face; listed in the roadmap.
7. **Coverage:** 102 mapped characters — full printable ASCII plus `– — ‘ ’ “ ” …`. No accented
   Latin-1, no `·`, `€`, `£`, `©`, `®`, `™`, no `°`, `±`, `×`. Note that U+00B7 (`·`) in body copy
   renders as tofu, which is why the specimen and demo only use ASCII punctuation.
8. **Metrics are consistent:** 1000 upm, `sTypoAscender` == `usWinAscent`-20 and
   `sTypoDescender` == `usWinDescender`-20, x-height 465, cap height 620 — line boxes behave the
   same on Windows, macOS and Linux.
9. **Only one weight pair:** Regular uses stroke radius 53, Bold radius 65, both from the same
   skeleton. There is no italic, no 500/900, no variable axis.
10. **Naming:** family `Carl Sans`, PS names `CarlSans-Regular`/`CarlSans-Bold`; `uniqueFontIdentifier`
    was just the PS name (now `CarlSans-Regular;3.000;2027`, the recommended form).

## What was deliberately left out

The archive's `intermediate/` folder contained **20 screenshots and stills taken from the reference
YouTube video** used as visual reference while drawing the glyphs. Those are someone else's
copyrighted video frames, so they are **not** redistributed in this public repo. Only the resulting
original vector work, the build code, and a clean specimen are published here.

No third-party font binary was in the archive at all — the shapes were drawn from scratch in
`build_carl_sans.py` and stroked into outlines, so there's nothing decompiled or extracted.

## Fixes applied on top of the source

| # | Change | Where |
| --- | --- | --- |
| 1 | `fsType 4 → 0` (installable embedding) | `src/build_carl_sans.py` |
| 2 | Copyright / designer / vendor URL / license description / license URL baked into the font | `src/build_carl_sans.py` |
| 3 | Real `head.created`/`modified`, `fontRevision 3.0`, vendor ID `ASCY` | `src/build_carl_sans.py` |
| 4 | `uniqueFontIdentifier` → `Name;Version;Year` form | `src/build_carl_sans.py` |
| 5 | WOFF2 + WOFF packaging, `css/carl-sans.css` | `tools/package_fonts.py`, `css/` |
| 6 | Clean printable specimen sheet | `tools/make_specimen.py` |
| 7 | Single-file offline landing page with embedded fonts | `tools/make_demo.py`, `index.html` |
| 8 | Licence + attribution docs | `LICENSE`, `ATTRIBUTION.md` |
