# Changelog

All notable changes to Carl Sans. This project ships human-readable versions in the repo
(`v3.0.0`) and `Version 3.000` inside the font files.

## [4.1.2], 2027-01-01

- The og image is gone: file deleted, `og:image` and `twitter:image` tags removed, the Twitter card
  falls back to `summary`, and the README no longer embeds or lists it. Title, description, URL,
  canonical and the schema.org block stay, so link previews still carry the name, the blurb and the
  creator.

## [4.1.1], 2027-01-01

- The two hero buttons are gone. The hero is the wordmark, the sentence, and the marquee, which is
  the whole point of the page. Install and credit stay in the nav and in their own sections.
- Their CSS went with them, no dead rules left behind, and og.png was re-shot to match.

## [4.1.0], 2027-01-01

Hero, buttons, tester and a phone pass.

**Hero**
- The mark no longer sits in front of the wordmark. "Ascy Sans" stands on its own, split into two
  masked words that rise at different times with a slight rotation and blur settling out, while the
  wordmark's tracking tightens a touch as it lands. No plain fade anywhere.
- Masked reveals across the page now carry a short blur out, so lines resolve instead of sliding.

**Buttons**
- The two hero buttons were rebuilt: the primary is a cream pill with dark type and a soft glow,
  the secondary is a hairline outline. Clear hierarchy, still no hover animation.

**Type tester**
- Opens empty with a dim "Type here..." placeholder instead of pre-filled sample text. The
  placeholder dims further once the line has focus.

**Navigation**
- Jumping from the nav (or any in-page link) marks where you landed: a light blooms behind that
  section's heading and fades out, and the heading nudges in. Repeat clicks restart it.

**Cursors**
- Up to 48px, hotspots recomputed from the pack again.

**Phones**
- Fixed a real layout bug: every section sat inside a second padded wrap, so section content was
  indented one gutter further than the hero. One gutter now, at every width, verified at 320, 360,
  390, 430, 768, 1024 and 1440 with zero horizontal overflow.
- Header fits down to 320px: nav icons step aside below 480 so the labels keep the space, then the
  secondary links drop and the type tightens below 420 and 360.
- The credit line's repo URL now wraps instead of pushing the page 27px wide on small screens.
- og.png regenerated from the current hero.

## [4.0.0], 2027-01-01

The rename, a stricter license, and a credit that follows the font.

**Name**
- Carl Sans is now **Ascy Sans**. The rename went into the binaries, not just the labels: family
  name, full name, PostScript name, unique ID, designer, vendor URL and license fields, all
  rewritten in both weights and re-exported to woff2 and woff. Files are now
  `AscySans-Regular.*` and `AscySans-Bold.*`.
- Repo moved to https://github.com/Ascyfr/ascy-sans, so the site is
  https://ascyfr.github.io/ascy-sans/ and the CDN path is
  `cdn.jsdelivr.net/gh/Ascyfr/ascy-sans@main/...`. CSS renamed to `css/ascy-sans.css`.

**Mark**
- The logo is an A, drawn from the bold A of the typeface itself so the mark and the wordmark are
  the same hand. Grey, not cream, so it sits back from the wordmark. The favicon uses the same
  mark on a near-black tile so it reads on light and dark tab bars.

**License, ASY-1.0**
- Rewritten. Use on your own projects stays free with credit required. **Modification is out**:
  no edits, subsets, conversions, renamed copies or derivative fonts. **Redistribution is out**:
  no re-uploads, no bundling into templates, themes, starter kits or packages. Web embedding on
  your own site is explicitly allowed and is not redistribution. The license text travels with the
  files.
- The licence columns on the site were flipped to match, and the copy no longer offers modifying
  the font as something you can do.

**Console credit**
- New `js/ascy-sans.js`: a 1 KB, dependency free one liner that prints the repo and
  https://ascy.is-a.dev/ in the console of any site that uses the font. It runs once, guards
  against double inclusion, and is silent if the console is unavailable. CSS cannot write to the
  console, so this is the only way to make the credit automatic. The name table carries the same
  URLs for anyone inspecting the font.
- The site's own recommended CDN snippet includes it, and the site itself runs it.

**Site**
- Nav links carry icons: keyboard, grid, plug, rosette and shield, one per link, still no icon
  used twice anywhere.
- Star button uses GitHub's own star glyph, filled in GitHub's star yellow.
- Hero buttons lost their arrows and became real buttons: `#131313` surface, hairline border,
  inner highlight, so they read as buttons at a glance. Still no hover animation.
- Cursor set bumped from 40px to 44px, hotspots recomputed from the pack.
- SEO: canonical URL, author and creator tags naming Ascy, Open Graph and Twitter card tags, a
  schema.org CreativeWork block naming Ascy as creator, and `assets/og.png`, a screenshot of the
  hero section, as the social image. The old specimen PNG is gone from the README and the repo.

## [3.2.0], 2027-01-01

Logo, tighter chrome, one icon per job, and a repo that ships only the font.

**Logo**
- The supplied mark is now the site icon and sits at the start of the wordmark: background keyed
  out to transparency from the flat colour, trimmed to the glyph, then rendered at 256px for the
  page and 128px on a rounded near-black tile for the favicon (so it still reads on light tab
  bars). Both are inlined as data URIs.
- Header brand carries the same mark and shrinks with the pill on scroll.

**Removed**
- The scroll progress hairline at the top of the page. The nav still morphs with scroll.
- The spec line under the hero buttons (regular + bold, 101 glyphs, formats, credit required).
- The footer's 1px rule, so the page ends on the copy alone.
- The warranty / OFL line under the licence columns.

**Icons**
- No icon appears twice anywhere. Every symbol in the sprite is now used exactly once and each
  one was drawn for its job: cloud, import, server and stack for the install tabs; download,
  archive, glyph and code for the format links; five different copy marks for the five code
  panels (copy, clipboard, terminal, brackets, quote); star, check, cross, scale, monitor, cube,
  printer, play, github.
- The eleven licence bullets that repeated one arrow now use a drawn rule instead of an icon.
- Copy buttons keep distinct marks so the panels do not look cloned.

**Header**
- The bare round GitHub icon became a star button that reads "star on github", collapsing to just
  the star on small screens.

**Links**
- Every mention of Ascy now points at https://ascy.is-a.dev/ : hero sub, credit heading, credit
  line, footer.
- The credit line puts the GitHub mark in front of the repo URL, on its own line.
- The hero buttons and the four format links no longer animate at all: no underline sweep, no
  icon nudge, no colour shift.

**Punctuation cell**
- Gets the same cursor spotlight as the marquee strips: a lit copy revealed by an eased radial
  mask, blooming to about 130px under the pointer and fading out when it leaves.

**Repo**
- Ships the font, the CSS, the site and the licence, nothing else. The generator and build
  tooling moved out, so there is no Python to read, run or maintain here. README rewritten to
  match.

## [3.1.2], 2027-01-01

Cursors up to 40px.

- The 32px frames read a shade small, so each cursor is now rendered at 40px from the pack's
  own 48px frame (shrunk, never upscaled, so the outlines stay crisp).
- Hotspots follow the artwork: they were hardcoded next to the data URIs, which left the 40px
  arrow pointing 2px away from its tip. They are now injected from `src/cursors.json` with the
  rest of the cursor data, so arrow sits at 12,9, link hand at 15,8 and the cross, beam and
  resize handles at about 18,19.
- `SIZE` in `tools/make_cursors.py` is the single knob: change it and re-run to move the whole
  set up or down.

## [3.1.1], 2027-01-01

Cursor pack swapped, reduced-motion override removed.

**Cursors**
- New 17-state Windows cursor pack. `tools/make_cursors.py` parses the .cur containers
  (icon frames plus a hotspot field) and pulls the native 32px frame for each state, so nothing is
  upscaled and the cursor stays at system size instead of getting chunky.
- States wired up: normal arrow as the default (hotspot 10,7), link hand on links and buttons
  (12,6), text beam in the editable line, precision cross over the marquee, horizontal resize on
  the size slider and an open grab hand while dragging it.
- The animated .ani variants (working / busy) are deliberately unused: CSS cursor images are static
  in Chrome and Edge, so they would freeze on frame one.
- `assets/cursors/` holds the extracted 32px art, `src/cursors.json` the encoded set.

**Motion**
- `prefers-reduced-motion` is no longer honoured: the marquee, masked reveals, magnetic glyphs and
  lerp scrolling all run regardless of the OS setting. The media query and every `reduced` guard
  are gone, verified by loading the page with reduce-motion forced on and watching the marquee
  transform keep changing.

## [3.1.0], 2027-01-01

Header, cursor set, marquee spotlight, code highlighting, and a copy pass.

**Cursor**
- The site now runs on a custom cursor set, inlined as data URIs with hotspots: dark arrow for
  default, pointing hand for links and buttons, I-beam in the editable line, precision crosshair
  over the marquee. The pack's own arrow shipped with an orange "?" help badge baked in, so
  `tools/make_cursors.py` rebuilds a clean arrow from it (largest dark blob, fresh white outline,
  faint glow) and exports every state at 48px. Sources are in `assets/cursors/`, the encoded set in
  `src/cursors.json`.

**Marquee spotlight**
- Both glyph strips get a lit copy stacked exactly on the white-on-dim originals. A cursor-following
  radial mask reveals white lettering where the pointer is, easing in with the radius blooming to
  about 210px and easing back out to nothing when the pointer leaves. The block also fades at both
  sides via a mask on the wrapper. Hovering either strip lights the whole block.
- Two bugs found while testing: `mask-composite: intersect` silently drops the reveal on the second
  strip in Chrome (the edge fade moved to the wrapper so each layer carries one mask), and mask
  coordinates live in the marquee row's translated space, so the spotlight had to subtract the drift
  to sit under the pointer.

**Glyph grid**
- Tooltips removed. Hover is now magnetic: letters within 132px of the pointer push away from it,
  lift and scale up to 1.44x, and brighten with distance falloff. Distances are measured from layout
  offsets, not cached rects, so the effect survives scrolling.

**Code blocks**
- Real syntax highlighting: a small tokenizer per language (html, css, js) colours comments,
  tags, attributes, properties, strings, keywords, numbers and punctuation, wrapped per line so
  each line highlights on hover. HTML snippets are entity-escaped in source so the browser does not
  parse them as markup (that bug had blanked the block).

**Header**
- Morphs on scroll: 56px tall at the top, settling to 46px with a tighter measure, denser fill,
  stronger border and smaller brand and links past 24px of scroll, all on the same easing curve.

**Smooth scrolling**
- No longer disabled when `ontouchstart` exists (that check was silently killing it on touchscreen
  laptops). Now gated on `(pointer: fine)` instead, with a slightly softer lerp of 0.082.

**Copy**
- Removed the hero eyebrow line and all numbered section tags.
- No em dashes and no en dashes anywhere on the page, including the glyph grid. Sentences were
  rewritten rather than swapped, so the punctuation reads naturally.
- Dropped the "free font" framing: the page now reads as a released typeface (title "Carl Sans by
  Ascy", hero heading the name itself), with the licence facts stated plainly.
- Docs swept for em dashes as well.

## [3.0.4], 2027-01-01

The header is now a floating, rounded bar.

- Fixed, inset from the top (14px) and the side gutters, capped at the 1044px content measure and
 centred, so it reads as a pill hovering over the page instead of a full-width strip.
- 999px radius, hairline border, translucent fill with `backdrop-filter: blur(20px) saturate(1.35)`
 and a soft drop shadow, so content blurs underneath it as you scroll.
- Stays visible at all times: the old hide-on-scroll-down behaviour is removed, since a floating bar
 is meant to keep floating. State now only deepens the background/border once you leave the top.
- GitHub link became a circular hover target inside the bar; nav height 56px desktop / 52px phone,
 three links kept on small screens.
- Anchor offset retuned to 92px to clear the floating bar; scroll progress hairline dimmed so it
 doesn't compete with it.

## [3.0.3], 2027-01-01

Landing page rebuilt as a type-led, container-free layout with real scroll motion.

- **No containers.** Every card, panel, app-window and the hero mockup are gone. Structure comes
 from whitespace, hairline rules and numbered section tags (01 to 06), no boxes anywhere.
- **Smooth scrolling.** Dependency-free lerp scrolling (~60 lines): wheel input is damped toward a
 target scroll position on rAF, while keyboard, scrollbar and anchor jumps stay native and re-sync
 the target. Disabled on touch devices and under `prefers-reduced-motion`.
- **Motion that isn't a fade.** Nothing animates opacity. Headings and copy are split into
 overflow-masked lines that slide up with a staggered `cubic-bezier(.16,1.3,1)`; the hero and
 sections reveal on `IntersectionObserver`; two full-bleed glyph marquees drift continuously and
 speed up with scroll velocity; links wipe an underline from the left; the glyph grid lifts and
 scales each letter on hover. Plus a scroll progress hairline and a nav that hides on scroll-down
 and returns on scroll-up.
- **Icon set drawn by hand.** A 13-symbol sprite on a 24px grid with 1.7 stroke (github, arrows,
 copy, check, x, download, terminal, code, doc, type, scale, monitor, cube, print, play), no icon
 font, no CDN, no emoji.
- Fixes: duplicate `id` collision that appended the glyph grid into the section element, hero
 subtitle stuck at `translateY(120%)` by a specificity conflict, marquee sequences running together
 without a separator, and copy buttons that were unreachable on touch (hover-only reveal).
- Mobile: three nav links kept at 420px, hand-split headline masks replaced with a single flowing
 mask so copy can wrap safely, no horizontal overflow at 390px.

## [3.0.2], 2027-01-01

The site is now set entirely in Carl Sans, no system or monospace fallback anywhere on the page.

- `--ui`, `--mono` and `--code` all resolve to Carl Sans; body copy moved to 14.5px / 1.6 to suit a
 display face, `--code` is a single-line switch if you want monospace code back.
- Glyphs Carl Sans doesn't have yet were removed from the markup instead of being left to fall
 back: `·` → CSS-drawn dots, `✓ ✕ →` → inline SVG icons, `→` in copy → plain wording.
- `<pre>` needed `font-family: inherit` (browsers force `monospace` on it via the UA stylesheet).
- Verified in-browser: 0 of 384 elements containing text resolve to a non-Carl family.

## [3.0.1], 2027-01-01

Site rebuild, the landing page now follows the dark, tight-tracked layout of a modern
status-page style UI (near-black canvas, warm off-white text, cream pill buttons, framed
app-window mockups, hairline cards). CSS is written from scratch for Carl Sans: no third-party
stylesheet is copied or hot-linked.

- New `index.html`: two-column hero with a "your-site.com" mockup, scroll hint, interactive
 app-window tester (sidebar + preview pane), specimen cards, glyph grid, four install paths,
 credit block and licence summary.
- Fonts still inlined as base64 WOFF2, so the page makes zero network requests and works offline.
- Layout scale matched to a 1044px measure with 8% side gutters.

## [3.0.0], 2027-01-01

First public release.

**Typeface**
- Two styles: Regular (400, stroke radius 53) and Bold (700, stroke radius 65).
- 102 characters: printable ASCII (`U+0020` to `U+007E`), plus en dash, em dash, curly single and
 double quotes, and ellipsis.
- 1000 upm, cap height 620, x-height 465, ascender 780, descender −240.
- Glyph shapes are generated from code (`src/build_carl_sans.py`), not traced from a font binary.
- Redrawn `9` with a normal curved bowl.

**Packaging**
- WOFF2 (~15 kB) and WOFF (~18 kB) added for the web; TTF for desktop/design apps.
- Ready-made `css/carl-sans.css` with `@font-face` rules, `font-display: swap`, weights 400/700.
- Font metadata now carries the credit requirement in `name` IDs 0, 9, 11, 13 and 14 inside every
 file, so the attribution travels with the font itself.
- `fsType` corrected from **4** (print & preview only, blocked free web embedding) to **0**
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

- Latin-1 accents (À to ÿ), `·`, `€`, `£`, `©`, `®`, `™`
- Kerning (`GPOS`/`kern`), ligatures
- Medium (500) / Black (900) weights, italic, variable `wght`
- `SS01` alternates (flat-topped `9`, chunky `a`)
