# Ascy Sans

**A chunky, rounded sans by Ascy. Personal and commercial use, credit required.**

Made by **Ascy** · [ascy.is-a.dev](https://ascy.is-a.dev/) · [github.com/Ascyfr](https://github.com/Ascyfr)

<img src="assets/logo.png" alt="Ascy Sans" width="88">

[![Ascy Sans by Ascy](assets/badge.svg)](https://github.com/Ascyfr/ascy-sans)

![Ascy Sans](assets/og.png)

---

## The one rule

Ascy Sans is released for personal and commercial work, unlimited projects, no signup. The one
condition is that you **credit Ascy as the creator**. One line, somewhere a human can see it:

> **Ascy Sans by Ascy, https://github.com/Ascyfr/ascy-sans**

Two things come with that: **the font files stay as they are** (no edits, no subsets, no renamed
copies) and **they do not travel** (no re-uploading, no bundling into templates or packages). Full
terms in [LICENSE](LICENSE) · copy-paste credit lines in [ATTRIBUTION.md](ATTRIBUTION.md).

```html
<!-- footer, /credits, /about, or CREDITS.md -->
<a href="https://github.com/Ascyfr/ascy-sans">Ascy Sans by Ascy</a>
```

---

## Quick start

### 1. CDN, nothing to download (fastest)

```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/Ascyfr/ascy-sans@main/css/ascy-sans.css">
<script src="https://cdn.jsdelivr.net/gh/Ascyfr/ascy-sans@main/js/ascy-sans.js"></script>
```

```css
h1 { font-family: "Ascy Sans", sans-serif; font-weight: 700; }
```

The second line is optional and prints the credit in every visitor's console. CSS cannot write to
the console, so a script is the only way to do it automatically.

Pin a version in production (`@main` → `@v4.0.0`) so an update cannot surprise you.

### 2. Self-host

```bash
git clone https://github.com/Ascyfr/ascy-sans
```

Copy `css/ascy-sans.css` and the `fonts/` folder into **your own project** and link the stylesheet.
The CSS uses relative paths, so it just works:

```html
<link rel="stylesheet" href="/css/ascy-sans.css">
```

Self-hosting on your own site is fine. Putting the files into something you publish or hand out is
redistribution and needs a separate license, so ask first.

### 3. Raw `@font-face` (no CSS file at all)

```css
@font-face {
 font-family: "Ascy Sans";
 src: url("https://cdn.jsdelivr.net/gh/Ascyfr/ascy-sans@main/fonts/woff2/AscySans-Regular.woff2") format("woff2"),
 url("https://cdn.jsdelivr.net/gh/Ascyfr/ascy-sans@main/fonts/woff/AscySans-Regular.woff") format("woff");
 font-weight: 400;
 font-display: swap;
}
@font-face {
 font-family: "Ascy Sans";
 src: url("https://cdn.jsdelivr.net/gh/Ascyfr/ascy-sans@main/fonts/woff2/AscySans-Bold.woff2") format("woff2"),
 url("https://cdn.jsdelivr.net/gh/Ascyfr/ascy-sans@main/fonts/woff/AscySans-Bold.woff") format("woff");
 font-weight: 700;
 font-display: swap;
}
```

### 4. Next.js / Vite / Webpack

```js
import localFont from "next/font/local";

const ascySans = localFont({
 src: [
 { path: "./fonts/AscySans-Regular.woff2", weight: "400", style: "normal" },
 { path: "./fonts/AscySans-Bold.woff2", weight: "700", style: "normal" },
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
| `css/ascy-sans.css` | Ready-made `@font-face` rules + `.ascy-sans` helpers. |
| `js/ascy-sans.js` | One-liner that prints the credit in the visitor's console. |
| `index.html` | Landing page: interactive specimen, install docs, glyph set. Type-led layout with no cards, smooth scroll and marquee motion, all set in Ascy Sans, embedded so it works offline. |
| `assets/badge.svg` | Optional badge for your README credit line. |
| `assets/logo.png` | The Ascy Sans mark, transparent. |
| `assets/favicon.png` | Site icon, the mark on the page background. |
| `assets/og.png` | The hero shot used for social previews. |
| `assets/cursors/` | Cursor art used by the site (arrow, link, text, cross, resize, grab), 44px. |
| `LICENSE` | Ascy Sans License 1.0. |

Two weights: **Regular (400)** and **Bold (700)**. No italics yet.

---

## The console credit

Drop this on any page that uses the font:

```html
<script src="https://cdn.jsdelivr.net/gh/Ascyfr/ascy-sans@main/js/ascy-sans.js"></script>
```

Every visitor's DevTools console then gets a small note with the repo and
[ascy.is-a.dev](https://ascy.is-a.dev/). It is about 1 KB, has no dependencies, does nothing else,
and runs once even if the script is included twice. The font file also carries the repo and the
author URL in its name table, so the credit travels inside the binary as well.

---

## Typeface facts

| | |
| --- | --- |
| Family | Ascy Sans |
| Styles | Regular 400, Bold 700 |
| Version | 3.100 |
| Units per em | 1000 |
| Ascender / Descender | 780 / -240 (line gap 80) |
| Cap height / x-height | 620 / 465 |
| Glyph count | 103 (incl. `.notdef`) |
| Format | TrueType outlines (`glyf`), 2 weights |
| Embedding flag | `fsType 0`, installable: free web & app embedding |
| Vendor ID | `ASCY` |
| Designer | Ascy, [ascy.is-a.dev](https://ascy.is-a.dev/) |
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

## Use it, do not edit it

What ships in this repo is the finished font. The source it was drawn from stays with Ascy, and
the files themselves are meant to stay exactly as they are: no edits, no subsets, no re-exports,
no derivative fonts, no renamed copies.

If you need something this version does not have (an accent set, another weight, a subset for a
specific platform), ask instead of forking. Ascy can usually sort it out.

---

## Roadmap

- [ ] Latin-1 accents (À to ÿ) and `·`, `€`, `£`, `©`, `®`, `™`
- [ ] Kerning pairs (AV, To, LT, …) via a `GPOS`/`kern` table
- [ ] Medium (500) and Black (900) weights
- [ ] Italic/oblique
- [ ] Variable font (`wght` axis)
- [ ] `SS01` alternate glyphs (the flat-topped `9`, chunky `a`)

Open an issue or reach out on [ascy.is-a.dev](https://ascy.is-a.dev/) if you want one of these
sooner.

---

## Credits & provenance

- **Typeface, outlines, design: Ascy** (2027). © Ascy.
- Design brief came from a typeface shown in a **yikes** video, [youtube.com/watch?v=yl2aehHilkU](https://www.youtube.com/watch?v=yl2aehHilkU)
 ([channel](https://www.youtube.com/@yikes)). Ascy Sans is an **original re-drawing** made from
 scratch in code: it is not extracted, decompiled or copied from any font file, and no third-party
 font binary or video frame is redistributed in this repo. It's an homage, not a clone.
- Built with [fontTools](https://github.com/fonttools/fonttools), NumPy, Pillow & OpenCV.

If you're the rights holder of a typeface you believe this resembles and you'd like changes,
open an issue and it'll be sorted.

---

## License

**Ascy Sans License 1.0** (ASY-1.0). Use it on your own projects, personal or commercial, with
**credit required**. You may not **modify** the font files, you may not **redistribute** them, and
you may not sell the files themselves or claim authorship.

→ Read [LICENSE](LICENSE) (it's short and in plain English) · [ATTRIBUTION.md](ATTRIBUTION.md) for
copy-paste credit lines.

Need different terms for your project (SIL OFL 1.1, CC BY 4.0, a redistribution license for a
theme or starter kit)? Ask, Ascy can license it that way.

```
Ascy Sans by Ascy, https://github.com/Ascyfr/ascy-sans
```
