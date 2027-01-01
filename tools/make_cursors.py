"""Build src/cursors.json, the cursor set inlined into index.html.

Reads Windows .cur files (a .cur is an icon container with a hotspot instead of a
planes/bit-count field) and pulls out the 32px frame plus its hotspot for each state the
site uses. Keeping the native 32px frame means the cursor renders at the system cursor
size instead of being scaled up and getting chunky.

    python3 tools/make_cursors.py /path/to/cursor-pack

Expected file names in the pack:

    01_normal_arrow.cur          04_link_hand.cur        05_grab_openhand.cur
    07_resize_horizontal.cur     14_precision_cross.cur  15_text_beam.cur

The animated .ani variants (working / busy) are not used: CSS cursor images are static
in Chrome and Edge, so they would just sit on frame one.

The output is committed, so a normal site build never needs to run this.
"""
import base64
import io
import json
import os
import struct
import sys

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SIZE = 40  # rendered size in CSS px. Bump this and re-run to change cursor size.

# key in cursors.json -> file in the pack
MAP = {
    "arrow": "01_normal_arrow.cur",
    "link": "04_link_hand.cur",
    "grab": "05_grab_openhand.cur",
    "resize": "07_resize_horizontal.cur",
    "cross": "14_precision_cross.cur",
    "text": "15_text_beam.cur",
}


def frames(path):
    """Yield (width, height, hotspot, png_bytes) for every frame in a .cur file."""
    data = open(path, "rb").read()
    reserved, kind, count = struct.unpack_from("<HHH", data, 0)
    if kind != 2:
        raise ValueError(f"{path} is not a cursor (type {kind})")
    for i in range(count):
        w, h, colors, res, xhot, yhot, size, offset = struct.unpack_from("<BBBBHHII", data, 6 + i * 16)
        blob = data[offset:offset + size]
        if blob[:8] == b"\x89PNG\r\n\x1a\n":
            img = Image.open(io.BytesIO(blob)).convert("RGBA")
        else:
            # wrap the DIB frame in a one-image .ico so Pillow can decode it
            ico = (struct.pack("<HHH", 0, 1, 1)
                   + struct.pack("<BBBBHHII", w or 256, h or 256, 0, 0, 1, 32, size, 22)
                   + blob)
            img = Image.open(io.BytesIO(ico)).convert("RGBA")
        buf = io.BytesIO()
        img.save(buf, "PNG", optimize=True)
        yield (w or 256), (h or 256), (xhot, yhot), buf.getvalue()


def pick(path, size=SIZE):
    """Return (data_uri, hotspot_x, hotspot_y) at `size`, downscaling if needed."""
    cards = list(frames(path))
    bigger = [c for c in cards if c[0] >= size]
    # smallest frame that is at least `size`, else the largest available
    best = min(bigger, key=lambda c: c[0]) if bigger else max(cards, key=lambda c: c[0])
    w, h, hot, png = best
    if w != size:  # scale the frame and its hotspot together
        img = Image.open(io.BytesIO(png)).convert("RGBA").resize((size, size), Image.LANCZOS)
        buf = io.BytesIO()
        img.save(buf, "PNG", optimize=True)
        png = buf.getvalue()
        hot = (round(hot[0] * size / w), round(hot[1] * size / w))
    return ("data:image/png;base64," + base64.b64encode(png).decode(), hot[0], hot[1])


def main(pack):
    out = {}
    for key, name in MAP.items():
        path = os.path.join(pack, name)
        if not os.path.exists(path):
            raise SystemExit(f"missing {path}")
        out[key] = pick(path)
        print(f"{key:8} {name:28} hotspot={out[key][1:]} {len(out[key][0]) / 1024:.1f} kB")
    dest = os.path.join(ROOT, "src", "cursors.json")
    json.dump(out, open(dest, "w"), separators=(",", ":"))
    print("wrote", dest, f"({os.path.getsize(dest) / 1024:.1f} kB)")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    main(sys.argv[1])
