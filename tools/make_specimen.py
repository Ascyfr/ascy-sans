"""Render assets/CarlSans-Specimen.png from the built TTFs.

Run from the repo root:  python3 tools/make_specimen.py
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(ROOT, "fonts", "ttf", "CarlSans-Regular.ttf")
BOLD = os.path.join(ROOT, "fonts", "ttf", "CarlSans-Bold.ttf")
OUT = os.path.join(ROOT, "assets", "CarlSans-Specimen.png")

INK = (17, 17, 19)
MUTED = (122, 122, 130)
ACCENT = (226, 18, 45)
PAPER = (255, 255, 255)
TINT = (245, 245, 247)

W, H = 1600, 2100
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

f_title = ImageFont.truetype(BOLD, 150)
f_sub = ImageFont.truetype(REG, 34)
f_lbl = ImageFont.truetype(BOLD, 22)
f_h2 = ImageFont.truetype(BOLD, 52)
f_alpha_r = ImageFont.truetype(REG, 58)
f_alpha_b = ImageFont.truetype(BOLD, 58)
f_body = ImageFont.truetype(REG, 30)
f_body_b = ImageFont.truetype(BOLD, 30)
f_small = ImageFont.truetype(REG, 22)


def label(txt, x, y, color=MUTED):
    d.text((x, y), txt.upper(), fill=color, font=f_lbl)


def rule(y, color=(232, 232, 236)):
    d.line([(70, y), (W - 70, y)], fill=color, width=2)


# ── header ────────────────────────────────────────────────────────────────
d.rectangle([0, 0, W, 14], fill=ACCENT)
d.text((70, 78), "Carl Sans", fill=INK, font=f_title)
d.text((78, 250), "A chunky, rounded, hand-drawn sans  /  Regular + Bold  /  102 ASCII + punctuation",
       fill=MUTED, font=f_sub)
d.rounded_rectangle((78, 310, 470, 366), radius=28, fill=ACCENT)
d.text((110, 320), "Free to use - Credit Ascy", fill=PAPER, font=f_lbl)
d.text((510, 322), "github.com/Ascyfr/carl-sans", fill=MUTED, font=f_small)

# ── big display lines ─────────────────────────────────────────────────────
rule(410)
label("Display / Bold", 70, 445)
d.text((70, 480), "What can I help with?", fill=INK, font=ImageFont.truetype(BOLD, 96))
d.text((70, 600), "The answer is 9!", fill=INK, font=ImageFont.truetype(BOLD, 96))

label("Display / Regular", 70, 730)
d.text((70, 765), "6/2(1+2)?  Continue", fill=INK, font=ImageFont.truetype(REG, 88))

# ── alphabet ──────────────────────────────────────────────────────────────
rule(900)
label("Uppercase", 70, 935)
d.text((70, 968), "ABCDEFGHIJKLM", fill=INK, font=f_alpha_r)
d.text((70, 1032), "NOPQRSTUVWXYZ", fill=INK, font=f_alpha_r)

label("Lowercase", 830, 935)
d.text((830, 968), "abcdefghijklm", fill=INK, font=f_alpha_r)
d.text((830, 1032), "nopqrstuvwxyz", fill=INK, font=f_alpha_r)

# ── numerals + punctuation ────────────────────────────────────────────────
rule(1120)
label("Numerals", 70, 1155)
d.text((70, 1190), "0123456789", fill=INK, font=ImageFont.truetype(BOLD, 72))

label("Punctuation", 830, 1155)
d.text((830, 1196), "!\"#$%&'()*+,-./", fill=INK, font=ImageFont.truetype(REG, 46))
d.text((830, 1252), ":;<=>?@[\\]^_`{|}~", fill=INK, font=ImageFont.truetype(REG, 46))
d.text((830, 1310), "\u2013\u2014 \u2018\u2019\u201c\u201d \u2026", fill=INK, font=ImageFont.truetype(REG, 46))

# ── paragraph ─────────────────────────────────────────────────────────────
rule(1380)
label("In text", 70, 1415)
d.text((70, 1452), "The quick brown fox jumps over the lazy dog, then asks:\n"
                    "\u201cwhy is 6/2(1+2) still arguing with people in 2027?\u201d",
       fill=INK, font=f_body, spacing=14)
d.text((70, 1560), "Sphinx of black quartz, judge my vow \u2014 1,234,567.89",
       fill=MUTED, font=f_body)

# ── weights + sizes ───────────────────────────────────────────────────────
rule(1640)
label("Weights", 70, 1675)
d.text((70, 1712), "Regular 400", fill=INK, font=ImageFont.truetype(REG, 56))
d.text((70, 1782), "Bold 700", fill=INK, font=ImageFont.truetype(BOLD, 56))

label("Sizes", 760, 1675)
for i, (sz, txt) in enumerate([(20, "20 / caption text"), (32, "32 / body copy"), (48, "48 / subhead")]):
    d.text((760, 1712 + i * 52), txt, fill=INK, font=ImageFont.truetype(REG, sz))

# ── footer ────────────────────────────────────────────────────────────────
d.rectangle([0, H - 150, W, H], fill=TINT)
d.text((70, H - 118), "Carl Sans by Ascy", fill=INK, font=f_h2)
d.text((70, H - 52), "Carl Sans Attribution License 1.0  \u2014  free for personal & commercial use, "
                     "credit required.", fill=MUTED, font=f_small)
d.text((W - 470, H - 100), "github.com/Ascyfr/carl-sans", fill=ACCENT, font=f_lbl)
d.text((W - 470, H - 66), "Created by Ascy, 2027", fill=MUTED, font=f_small)

os.makedirs(os.path.dirname(OUT), exist_ok=True)
img.save(OUT, optimize=True)
print("saved", OUT)
