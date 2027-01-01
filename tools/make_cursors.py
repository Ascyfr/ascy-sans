"""Build src/cursors.json, the cursor set inlined into index.html.

The site uses a dark pixel-art cursor pack (arrow, link hand, text I-beam, precision
crosshair). The pack's own arrow ships bundled with an orange "?" help badge, so this
script rebuilds a clean arrow from it: keep the largest dark blob (the arrow), re-draw a
white outline around it, add a faint outer glow, and export at 48px with a hotspot.

Point SOURCE at the unpacked pack before running:

    python3 tools/make_cursors.py /path/to/unpacked-pack

Only needs to be re-run if the cursor art changes. The result is committed, so building
the site does not require this step.
"""
import base64
import glob
import io
import json
import os
import sys

import numpy as np
from PIL import Image
from scipy import ndimage

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SIZE = 48


def data_uri(im):
    buf = io.BytesIO()
    im.convert("RGBA").save(buf, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()


def tip(im):
    a = np.array(im.convert("RGBA"))
    ys, xs = np.where(a[..., 3] > 80)
    i = np.argmin(ys * 1000 + xs)
    return int(xs[i]), int(ys[i])


def centre(im):
    a = np.array(im.convert("RGBA"))
    ys, xs = np.where(a[..., 3] > 80)
    return int((xs.min() + xs.max()) / 2), int((ys.min() + ys.max()) / 2)


def rebuild_arrow(path):
    im = Image.open(path).convert("RGBA")
    a = np.array(im).astype(int)
    lum = a[..., 0] * 0.299 + a[..., 1] * 0.587 + a[..., 2] * 0.114
    dark = (lum < 140) & (a[..., 3] > 90)
    lab, n = ndimage.label(dark)
    sizes = ndimage.sum(dark, lab, range(1, n + 1))
    body = lab == (np.argmax(sizes) + 1)          # the arrow, not the badge or its shadow
    ring = ndimage.binary_dilation(body, iterations=3) & ~body
    halo = (ndimage.binary_dilation(body, iterations=4)
            & ~ndimage.binary_dilation(body, iterations=3))
    out = np.zeros((*body.shape, 4), dtype=np.uint8)
    out[ring] = (255, 255, 255, 255)
    out[body] = (14, 14, 16, 255)
    out[..., 3] = np.where(halo, 40, out[..., 3])
    img = Image.fromarray(out)
    arrow = img.crop(img.getbbox())
    side = max(arrow.size) + 4
    canvas = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    canvas.paste(arrow, (2, 2))
    small = canvas.resize((SIZE, SIZE), Image.LANCZOS)
    sx = SIZE / side
    a2 = np.array(canvas)
    ys, xs = np.where(a2[..., 3] > 80)
    i = np.argmin(ys * 1000 + xs)
    return small, (round(xs[i] * sx), round(ys[i] * sx))


def main(pack):
    def one(folder):
        return Image.open(sorted(glob.glob(os.path.join(pack, folder, "*-1.png")))[0])

    arrow, arrow_hot = rebuild_arrow(
        sorted(glob.glob(os.path.join(pack, "Help", "*-4.png")))[0])

    out = {
        "arrow": (data_uri(arrow), *arrow_hot),
        "link": (data_uri(one("Link")), *tip(one("Link"))),
        "text": (data_uri(one("Text")), *centre(one("Text"))),
        "precision": (data_uri(one("Precision")), *centre(one("Precision"))),
        "move": (data_uri(one("Move")), *centre(one("Move"))),
    }
    dest = os.path.join(ROOT, "src", "cursors.json")
    json.dump(out, open(dest, "w"), separators=(",", ":"))
    print("wrote", dest, f"({os.path.getsize(dest) / 1024:.1f} kB)")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    main(sys.argv[1])
