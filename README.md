# Carl Sans

**A chunky, rounded sans by Ascy. Personal and commercial use, credit required.**

Made by **Ascy** · [github.com/Ascyfr](https://github.com/Ascyfr)

[![Carl Sans by Ascy](assets/badge.svg)](https://github.com/Ascyfr/carl-sans)

![Carl Sans specimen](assets/CarlSans-Specimen.png)

---

## The one rule

Carl Sans is **free**, personal, commercial, unlimited projects, no signup, no payment.
You just have to **credit Ascy as the creator**. One line, somewhere a human can see it:

> **Carl Sans by Ascy, https://github.com/Ascyfr/carl-sans**

That's it. Full terms in [LICENSE](LICENSE) · copy-paste credit snippets in [ATTRIBUTION.md](ATTRIBUTION.md).

```html
<!-- footer, /credits, /about, or CREDITS.md -->
<a href="https://github.com/Ascyfr/carl-sans">Carl Sans by Ascy</a>
```

---

## Quick start

### 1. CDN, nothing to download (fastest)

```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/Ascyfr/carl-sans@main/css/carl-sans.css">
```

```css
h1 { font-family: "Carl Sans", sans-serif; font-weight: 700; }
```

Pin a version in production (`@main` → `@v3.0.0`) so an update can't surprise you.

### 2. Self-host

```bash
git clone https://github.com/Ascyfr/carl-sans
```

Copy `css/carl-sans.css` + the `fonts/` folder into your project and link the stylesheet, the CSS uses relative paths, so it just works:

```html
<link rel="stylesheet" href="/css/carl-sans.css">
```

### 3. Raw `@font-face` (no CSS file at all)

```css
@font-face {
 font-family: "Carl Sans";
 src: url("https://cdn.jsdelivr.net/gh/Ascyfr/carl-sans@main/fonts/woff2/CarlSans-Regular.woff2") format("woff2"),
 url("https://cdn.jsdelivr.net/gh/Ascyfr/carl-sans@main/fonts/woff/CarlSans-Regular.woff") format("woff");
 font-weight: 400;
 font-display: swap;
}
@font-face {
 font-family: "Carl Sans";
 src: url("https://cdn.jsdelivr.net/gh/Ascyfr/carl-sans@main/fonts/woff2/CarlSans-Bold.woff2") format("woff2"),
 url("https://cdn.jsdelivr.net/gh/Ascyfr/carl-sans@main/fonts/woff/CarlSans-Bold.woff") format("woff");
 font-weight: 700;
 font-display: swap;
}
```

### 4. Next.js / Vite / Webpack

```js
import localFont from "next/font/local";

const carlSans = localFont({
 src: [
 { path: "./fonts/CarlSans-Regular.woff2", weight: "400", style: "normal" },
 { path: "./fonts/CarlSans-Bold.woff2", weight: "700", style: "normal" },
 ],
 display: "swap",
});
```

---

## What's in the box

| Path | What |
| --- | --- |
| `fonts/woff2/` | **Use these on the web.** ~15 KB per weight. |
| `fonts/woff/` | Fallback for ancient browsers. |
| `fonts/ttf/` | Desktop install (Windows/macOS/Linux), mobile, Photoshop, Figma, print. |
| `css/carl-sans.css` | Ready-made `@font-face` rules + `.carl-sans` helpers. |
| `index.html` | Landing page: interactive specimen, install docs, glyph set. Type-led layout with no cards, smooth scroll and marquee motion, all set in Carl Sans, embedded so it works offline. |
| `assets/CarlSans-Specimen.png` | Printable specimen sheet. |
| `assets/badge.svg` | Optional badge for your README credit line. |
| `assets/cursors/` | Cursor art used by the site (arrow, link, text, cross, resize, grab), native 32px. |
| `src/cursors.json` | The same set encoded as data URIs with their hotspots, inlined by the build. |
| `src/build_carl_sans.py` | The whole typeface as code, every glyph is a list of curves. |
| `tools/` | WOFF conversion, specimen renderer, demo builder. |
| `LICENSE` | Carl Sans Attribution License 1.0. |

Two weights: **Regular (400)** and **Bold (700)**. No italics yet.

---

## Typeface facts

| | |
| --- | --- |
| Family | Carl Sans |
| Styles | Regular 400, Bold 700 |
| Version | 3.000 |
| Units per em | 1000 |
| Ascender / Descender | 780 / −240 (line gap 80) |
| Cap height / x-height | 620 / 465 |
| Glyph count | 103 (incl. `.notdef`) |
| Format | TrueType outlines (`glyf`), 2 weights |
| Embedding flag | `fsType 0`, installable: free web & app embedding |
| Vendor ID | `ASCY` |
| File size | 38 KB `.ttf` · 15 KB `.woff2` per weight |

### Character set, 102 characters

```
ABCDEFGHIJKLMNOPQRSTUVWXYZ
abcdefghijklmnopqrstuvwxyz
0123456789
!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~
‘ ’ “ ” …
```

Full printable ASCII, plus en dash, em dash, curly quotes and ellipsis.

### Good to know

- **No accented Latin.** `á é ü ñ ç ø` etc. are **not** in this version, it's a display font for
 English/ASCII text right now. Accented sets are the top of the [roadmap](#roadmap).
- **No kerning, no ligatures, no OpenType features.** Spacing is baked into the advance widths,
 which is fine for the intended display/chunky use but not for long-form body text.
- **No italics or additional weights yet.**
- Because there's no `·` (U+00B7) or `€`/`£`, don't use it for prices in those currencies or for
 UI strings that rely on middle dots.
- The font is metric-simple on purpose: `sTypoAscender`/`usWinAscent` match, so it behaves
 predictably across Windows/macOS/Linux.

---

## Render it, tweak it, rebuild it

Carl Sans isn't a traced or downloaded font file, it's **generated from source code**. Every
glyph is a list of quadratic/cubic curves in `src/build_carl_sans.py`, which is stroked at a
given radius to make each weight.

```bash
pip install fonttools numpy pillow opencv-python brotli

python3 src/build_carl_sans.py # → fonts/ttf/*.ttf
python3 tools/package_fonts.py # → fonts/woff2/*.woff2 + fonts/woff/*.woff
python3 tools/make_specimen.py # → assets/CarlSans-Specimen.png
python3 tools/make_demo.py # → index.html (fonts inlined)
```

Want bolder? Change `stroke_radius`. Want a new glyph? Add a curve list to
`build_glyph_defs()`. One script, no design app required.

**Modify it as much as you like**, just keep the credit and note that you changed it.

---

## Roadmap

- [ ] Latin-1 accents (À to ÿ) and `·`, `€`, `£`, `©`, `®`, `™`
- [ ] Kerning pairs (AV, To, LT, …) via a `GPOS`/`kern` table
- [ ] Medium (500) and Black (900) weights
- [ ] Italic/oblique
- [ ] Variable font (`wght` axis)
- [ ] `SS01` alternate glyphs (the flat-topped `9`, chunky `a`)

Open an issue if you want one of these sooner.

---

## Credits & provenance

- **Typeface, outlines, build system: Ascy** (2027). © Ascy.
- Design brief came from a typeface shown in a **yikes** video, [youtube.com/watch?v=yl2aehHilkU](https://www.youtube.com/watch?v=yl2aehHilkU)
 ([channel](https://www.youtube.com/@yikes)). Carl Sans is an **original re-drawing** made from
 scratch in code: it is not extracted, decompiled or copied from any font file, and no third-party
 font binary or video frame is redistributed in this repo. It's an homage, not a clone.
- Built with [fontTools](https://github.com/fonttools/fonttools), NumPy, Pillow & OpenCV.

If you're the rights holder of a typeface you believe this resembles and you'd like changes,
open an issue and it'll be sorted.

---

## License

**Carl Sans Attribution License 1.0** (CSAL-1.0), free to use, modify, embed and redistribute,
including commercially. **Credit required.** You may not resell the font files themselves or
claim authorship.

→ Read [LICENSE](LICENSE) (it's short and in plain English) · [ATTRIBUTION.md](ATTRIBUTION.md) for
copy-paste credit lines.

Need **SIL OFL 1.1** or **CC BY 4.0** for your project's policy? Open an issue, Ascy can
dual-license it.

```
Carl Sans by Ascy, https://github.com/Ascyfr/carl-sans
```
