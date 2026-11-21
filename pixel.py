#!/usr/bin/env python3
"""Evening workshop pixel banner for Awesome Craft QuantumComputing. Original scene, no brand marks."""
from pathlib import Path

P = 8
W = 100
H = 34  # 800x272
out = []


def r(x, y, w, h, c, cls=None, extra=""):
    a = f' class="{cls}"' if cls else ""
    out.append(
        f'<rect x="{x*P}" y="{y*P}" width="{w*P}" height="{h*P}" fill="{c}"{a}{extra}/>'
    )


F = {
    "A": ["010", "101", "111", "101", "101"],
    "C": ["011", "100", "100", "100", "011"],
    "E": ["111", "100", "110", "100", "111"],
    "F": ["111", "100", "110", "100", "100"],
    "M": ["101", "111", "111", "101", "101"],
    "N": ["101", "111", "101", "101", "101"],
    "O": ["111", "101", "101", "101", "111"],
    "Q": ["111", "101", "101", "111", "001"],
    "R": ["110", "101", "110", "101", "101"],
    "T": ["111", "010", "010", "010", "010"],
    "U": ["101", "101", "101", "101", "011"],
    " ": ["000", "000", "000", "000", "000"],
}

style = """
<style>
.tw{animation:tw 2.4s steps(2) infinite}
@keyframes tw{0%,100%{opacity:1}50%{opacity:.15}}
.glow{animation:glow 1.6s steps(3) infinite}
.glow2{animation:glow 1.8s steps(3) infinite .5s}
.glow3{animation:glow 2s steps(3) infinite 1s}
@keyframes glow{0%,100%{opacity:.35}50%{opacity:1}}
.led{animation:led 1.2s steps(2) infinite}
.led2{animation:led 1.6s steps(2) infinite .4s}
.led3{animation:led 2s steps(2) infinite .8s}
@keyframes led{0%,100%{opacity:1}50%{opacity:.2}}
</style>
"""


def glyph(ch, x, y, col="#e8f0e8"):
    rows = F[ch]
    for dy, row in enumerate(rows):
        for dx, bit in enumerate(row):
            if bit == "1":
                r(x + dx, y + dy, 1, 1, col)


sky = ["#10141c", "#141820", "#1a2030", "#222838", "#2a3040", "#323848", "#3a404c"]
for i, c in enumerate(sky):
    r(0, i * 3, W, 3, c)
r(0, 20, W, 2, "#5a7a6a")
r(0, 22, W, 2, "#3a5044")
r(0, 24, W, 10, "#2a2018")
r(0, 24, W, 1, "#4a3828")
for x in range(0, W, 8):
    r(x, 25, 1, 9, "#231610")

title = "CRAFT QUANTUM"
tx, ty = 22, 2
for i, ch in enumerate(title):
    glyph(ch, tx + i * 4, ty, "#e8f0e8")

# Window with cool night light
r(5, 8, 15, 12, "#1c2228")
r(6, 9, 13, 10, "#6a8ad0", "glow")
r(11, 9, 1, 10, "#1c2228")
r(6, 13, 13, 1, "#1c2228")

# Optical table (generic, no vendor marks) with glowing nodes
r(28, 21, 42, 2, "#4a5560")
r(29, 23, 2, 7, "#3a444c")
r(66, 23, 2, 7, "#3a444c")
r(28, 21, 42, 1, "#6a7a84")
# breadboard holes hint
for x in range(31, 68, 3):
    r(x, 21, 1, 1, "#2a3238")

# two small generic optic mounts and a beam
r(34, 16, 3, 5, "#8a9aa4")
r(35, 14, 1, 2, "#c8d0d4")
r(52, 16, 3, 5, "#8a9aa4")
r(53, 14, 1, 2, "#c8d0d4")
r(36, 15, 17, 1, "#c8a0e8", "glow2")
# glowing "qubit" nodes (abstract dots, not a chip logo)
r(38, 17, 2, 2, "#b48ae8", "glow")
r(44, 17, 2, 2, "#7ec8c0", "glow3")
r(50, 17, 2, 2, "#b48ae8", "glow2")

# Right: small rack / controller with LEDs
r(76, 12, 18, 16, "#2a3238")
r(77, 13, 16, 2, "#1c2228")
r(77, 16, 16, 11, "#1c2228")
r(78, 14, 2, 1, "#5ae07a", "led")
r(81, 14, 2, 1, "#e8c84a", "led2")
r(84, 14, 2, 1, "#c8a0e8", "led3")
# abstract circuit traces
for i, y in enumerate([18, 20, 22, 24]):
    r(78, y, 10 - (i % 3) * 2, 1, "#4a5560")
    r(78 + 10 - (i % 3) * 2, y, 1, 1, "#7ec8c0", "glow")

# Plant
r(96, 20, 1, 4, "#4a3020")
r(95, 18, 3, 2, "#3d6a38", "glow2")

svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*P} {H*P}" '
    f'width="{W*P}" height="{H*P}" shape-rendering="crispEdges">'
    f"{style}{''.join(out)}</svg>\n"
)
dest = Path(__file__).resolve().parent / "assets" / "craft-quantumcomputing.svg"
dest.parent.mkdir(exist_ok=True)
dest.write_text(svg)
print("wrote", dest, "rects", len(out))
