# Attributing Ascy Sans

Ascy Sans is free to use. The license has exactly one condition: **credit Ascy as the creator.**
Two more things come with it: **do not modify the font files** and **do not redistribute them.**

Copy whichever line fits your project.

## HTML (footer, about page, credits page)

```html
<a href="https://github.com/Ascyfr/ascy-sans">Ascy Sans by Ascy</a>
```

With a badge, for a README:

```html
[![Ascy Sans by Ascy](https://raw.githubusercontent.com/Ascyfr/ascy-sans/main/assets/badge.svg)](https://github.com/Ascyfr/ascy-sans)
```

## Plain text (CREDITS.md, game credits, app licenses dialog)

```
Ascy Sans by Ascy, https://github.com/Ascyfr/ascy-sans
Licensed under the Ascy Sans License 1.0 (credit required, no modification, no redistribution).
```

## Markdown

```md
Typeface: [Ascy Sans](https://github.com/Ascyfr/ascy-sans) by Ascy, credit required.
```

## In print / packaging / video

> Typeface: Ascy Sans by Ascy (github.com/Ascyfr/ascy-sans)

Put it in the colophon, the credits crawl, or the video description.

## In a CSS comment (nice to have)

```css
/* Ascy Sans by Ascy, https://github.com/Ascyfr/ascy-sans */
```

## In the browser console (automatic)

One line, and every visitor's console shows the credit:

```html
<script src="https://cdn.jsdelivr.net/gh/Ascyfr/ascy-sans@main/js/ascy-sans.js"></script>
```

CSS cannot write to the console, so this is the only way to make it automatic. The font file's
own metadata also carries the repo and https://ascy.is-a.dev/ for anyone inspecting the font.

---

### Where the credit should live

| You built… | Put the credit in… |
| --- | --- |
| A website | Footer, `/credits` or `/about` page |
| A web app / SaaS | Footer or the "About / Licenses" screen |
| A desktop or mobile app | About window or the licenses list |
| A game | Credits screen |
| Print / merch / packaging | Colophon or credits line |
| A video | Description or end credits |
| An open-source repo | `README.md` or `CREDITS.md` |

The credit needs to be **visible to an end user**, not just a comment buried in source code, and
not only in the `name` table of the font file (those notices must stay too, but they are not a
substitute for the user-facing credit).

### What is not allowed

- **Modifying the font files.** No edits, no subsets, no conversions, no renamed copies, no
  derivative typefaces. Use the files as they ship.
- **Redistributing the files.** Do not re-upload them to font sites, mirrors or CDNs, and do not
  put them inside a template, theme, starter kit, asset pack or package that other people
  download. Point people at https://github.com/Ascyfr/ascy-sans instead.

Serving `AscySans-*.woff2` from your own server to your own pages is embedding, not
redistribution, and it is exactly what the font is for.

Thanks for crediting. It takes ten seconds and it's the whole price.
