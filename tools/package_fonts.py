"""Convert the built TTFs into WOFF2 + WOFF for the web.

Run from the repo root:  python3 tools/package_fonts.py
Requires: pip install fonttools brotli
"""
import os
from fontTools.ttLib import TTFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STYLES = ["Regular", "Bold"]

for style in STYLES:
    src = os.path.join(ROOT, "fonts", "ttf", f"CarlSans-{style}.ttf")
    if not os.path.exists(src):
        raise SystemExit(f"missing {src} — run src/build_carl_sans.py first")
    for flavor, folder in (("woff2", "woff2"), ("woff", "woff")):
        out_dir = os.path.join(ROOT, "fonts", folder)
        os.makedirs(out_dir, exist_ok=True)
        out = os.path.join(out_dir, f"CarlSans-{style}.{flavor}")
        font = TTFont(src)
        font.flavor = flavor
        font.save(out)
        print(f"{os.path.relpath(out, ROOT)}  {os.path.getsize(out) / 1024:.1f} kB")
