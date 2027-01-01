"""Inline the built woff2 files into the demo page so index.html works with zero
network requests (offline, file://, and the GitHub Pages landing page).

Run from the repo root:  python3 tools/make_demo.py
"""
import base64
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def b64(path):
    with open(path, "rb") as fh:
        return base64.b64encode(fh.read()).decode()


tpl = open(os.path.join(ROOT, "tools", "template_index.html"), encoding="utf-8").read()
out = (tpl
       .replace("__REG_WOFF2__", b64(os.path.join(ROOT, "fonts", "woff2", "CarlSans-Regular.woff2")))
       .replace("__BOLD_WOFF2__", b64(os.path.join(ROOT, "fonts", "woff2", "CarlSans-Bold.woff2"))))

# cursor images are generated once by tools/make_cursors.py and inlined here so the
# page stays a single self-contained file (works offline and in the preview iframe)
CURSORS = json.load(open(os.path.join(ROOT, "src", "cursors.json"), encoding="utf-8"))
out = (out
       .replace("__CUR_ARROW__", CURSORS["arrow"][0])
       .replace("__CUR_LINK__", CURSORS["link"][0])
       .replace("__CUR_TEXT__", CURSORS["text"][0])
       .replace("__CUR_CROSS__", CURSORS["cross"][0])
       .replace("__CUR_RESIZE__", CURSORS["resize"][0])
       .replace("__CUR_GRAB__", CURSORS["grab"][0])
       .replace("__HOT_ARROW__", "%d %d" % tuple(CURSORS["arrow"][1:]))
       .replace("__HOT_LINK__", "%d %d" % tuple(CURSORS["link"][1:]))
       .replace("__HOT_TEXT__", "%d %d" % tuple(CURSORS["text"][1:]))
       .replace("__HOT_CROSS__", "%d %d" % tuple(CURSORS["cross"][1:]))
       .replace("__HOT_RESIZE__", "%d %d" % tuple(CURSORS["resize"][1:]))
       .replace("__HOT_GRAB__", "%d %d" % tuple(CURSORS["grab"][1:])))

dest = os.path.join(ROOT, "index.html")
with open(dest, "w", encoding="utf-8") as fh:
    fh.write(out)
print(f"wrote {dest} ({os.path.getsize(dest) / 1024:.0f} KB, fonts embedded)")
