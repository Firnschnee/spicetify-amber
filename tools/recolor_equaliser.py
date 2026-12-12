"""Turn Spotify's green 'now playing' equaliser into amber and emit user.css rules.

Usage: python tools/recolor_equaliser.py <path to Spotify\\Apps\\xpui\\images>
The GIF is recoloured by editing its colour table only; frames stay untouched.
"""
import base64
import sys
from pathlib import Path

from gif_palette import tables

GREEN = bytes((0x1D, 0xB9, 0x54))
AMBER = bytes((0xFA, 0xBD, 0x2F))

images = Path(sys.argv[1])

gif = bytearray((images / "equaliser-animated-green.gif").read_bytes())
hits = 0
for off, n in tables(gif):
    for i in range(n):
        p = off + 3 * i
        if gif[p:p + 3] == GREEN:
            gif[p:p + 3] = AMBER
            hits += 1
if not hits:
    sys.exit("green not found in GIF colour table")

svg = (images / "equaliser-green.svg").read_text(encoding="utf-8")
if "#1DB954" not in svg.upper():
    sys.exit("green not found in SVG")
svg = svg.replace("#1DB954", "#FABD2F").replace("#1db954", "#fabd2f")

gif_uri = "data:image/gif;base64," + base64.b64encode(bytes(gif)).decode()
svg_uri = "data:image/svg+xml;base64," + base64.b64encode(svg.encode()).decode()
print(f'img[src*="equaliser-animated-green"] {{\n  content: url("{gif_uri}");\n}}\n')
print(f'img[src*="equaliser-green.svg"] {{\n  content: url("{svg_uri}");\n}}')
