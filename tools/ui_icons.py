"""Makes Kit Core's small settings-window textures (media/*.tga), drawn big
and scaled down for smooth edges. White shapes are tinted in game, so one
texture serves any colour; the warning triangle keeps its own blue (#56B4E9,
colour-blind safe against the kits' gold) with a dark "!" cut in.
Run: python3 tools/ui_icons.py (needs Pillow)."""
from PIL import Image, ImageDraw
import os

OUT = os.path.join(os.path.dirname(__file__), "..", "media")
S, N = 256, 32  # drawn at S, saved at N


def save(img, name):
    img.resize((N, N), Image.LANCZOS).save(os.path.join(OUT, name + ".tga"))


# The warning triangle: blue, with a dark "!" in it.
img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
d = ImageDraw.Draw(img)
d.polygon([(S / 2, 14), (S - 10, S - 22), (10, S - 22)], fill=(86, 180, 233, 255))
dark = (11, 9, 16, 255)
d.rounded_rectangle([S / 2 - 13, 86, S / 2 + 13, 168], radius=12, fill=dark)
d.ellipse([S / 2 - 15, 184, S / 2 + 15, 214], fill=dark)
save(img, "warn")

# The profile mark: a bookmark outline, white (tinted in game).
img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
d = ImageDraw.Draw(img)
w = 22
pts = [(62, 20), (194, 20), (194, 236), (128, 176), (62, 236)]
d.line(pts + [pts[0]], fill=(255, 255, 255, 255), width=w, joint="curve")
save(img, "mark")

# A round dot, white (the changed mark, the switch's knob).
img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
ImageDraw.Draw(img).ellipse([16, 16, S - 16, S - 16], fill=(255, 255, 255, 255))
save(img, "dot")
