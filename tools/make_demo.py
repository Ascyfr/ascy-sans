"""Inline the built woff2 files into the demo page so index.html works with zero
network requests (offline, file://, and the GitHub Pages landing page).

Run from the repo root:  python3 tools/make_demo.py
"""
import base64
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def b64(path):
    with open(path, "rb") as fh:
        return base64.b64encode(fh.read()).decode()


tpl = open(os.path.join(ROOT, "tools", "template_index.html"), encoding="utf-8").read()
out = (tpl
       .replace("__REG_WOFF2__", b64(os.path.join(ROOT, "fonts", "woff2", "CarlSans-Regular.woff2")))
       .replace("__BOLD_WOFF2__", b64(os.path.join(ROOT, "fonts", "woff2", "CarlSans-Bold.woff2"))))

dest = os.path.join(ROOT, "index.html")
with open(dest, "w", encoding="utf-8") as fh:
    fh.write(out)
print(f"wrote {dest} ({os.path.getsize(dest) / 1024:.0f} KB, fonts embedded)")
