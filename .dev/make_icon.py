"""The Tweaks icon: a wrench.

Run from the addon folder: python -B .dev/make_icon.py media/Tweaks-Icon.tga [preview folder]
(Pillow). It writes a 64x64 32-bit TGA, as the 1.12 client reads; with a
preview folder, two enlarged PNGs to look at. The look is the family's
(ActionBars' first): a dark round backdrop, the addons' orange, the part that
matters lit."""
import math
import sys
from PIL import Image, ImageDraw, ImageFilter

S = 256
ORANGE, ORANGE_HI, ORANGE_LO = (255, 158, 56), (255, 214, 150), (178, 110, 39)
DIM, DIM_HI, DIM_LO = (120, 92, 66), (170, 140, 110), (84, 64, 46)
BLACK = (0, 0, 0, 255)


def wrench(d, g):  # a wrench, lying corner to corner
    a = math.radians(-45)
    ux, uy, px, py = math.cos(a), math.sin(a), -math.sin(a), math.cos(a)
    def pt(t, w):
        return (128 + ux * t + px * w, 128 + uy * t + py * w)
    handle = [pt(-86, -14), pt(40, -14), pt(40, 14), pt(-86, 14)]
    d.polygon([pt(-92, -20), pt(44, -20), pt(44, 20), pt(-92, 20)], fill=BLACK)
    hx, hy = pt(70, 0)
    d.ellipse((hx - 46, hy - 46, hx + 46, hy + 46), fill=BLACK)
    d.ellipse((hx - 40, hy - 40, hx + 40, hy + 40), fill=ORANGE)
    d.polygon(handle, fill=ORANGE)
    d.line([pt(-80, -5), pt(36, -5)], fill=ORANGE_HI, width=7)
    d.polygon([pt(60, -16), pt(120, -22), pt(120, 22), pt(60, 16)], fill=(12, 10, 8, 255))
    ex, ey = pt(-80, 0)
    d.ellipse((ex - 9, ey - 9, ex + 9, ey + 9), fill=ORANGE_LO)
    g.polygon(handle, fill=(255, 158, 56, 120))
    g.ellipse((hx - 46, hy - 46, hx + 46, hy + 46), fill=(255, 158, 56, 120))


def render(draw):
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(img).ellipse((6, 6, S - 6, S - 6), fill=(12, 10, 8, 235))
    layer = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    glow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    draw(ImageDraw.Draw(layer), ImageDraw.Draw(glow))
    out = Image.alpha_composite(img, glow.filter(ImageFilter.GaussianBlur(10)))
    out = Image.alpha_composite(out, layer)
    mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mask).ellipse((6, 6, S - 6, S - 6), fill=255)
    out.putalpha(Image.composite(out.getchannel("A"), Image.new("L", (S, S), 0), mask))
    return out.resize((64, 64), Image.LANCZOS)


small = render(wrench)
small.save(sys.argv[1])
if len(sys.argv) < 3:
    sys.exit()
from pathlib import Path
out_dir = Path(sys.argv[2])
small.resize((256, 256), Image.NEAREST).save(out_dir / "preview_big.png")
# What the minimap shows: 20x20 on a green map.
bg = Image.new("RGBA", (40, 40), (90, 110, 80, 255))
bg.alpha_composite(small.resize((20, 20), Image.LANCZOS), (10, 10))
bg.resize((160, 160), Image.NEAREST).save(out_dir / "preview_minimap.png")
