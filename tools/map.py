#!/usr/bin/env python3
"""Put the hub's map together: one painted ocean, an island cut from each
world's aerial painting, fog over the worlds still to come, and a dark
trench for The Deep Six.

Positions (percent of the map) come from worlds/hub.json and the world files,
so the labels on the page land on their islands.

    python3 tools/map.py      # writes site/assets/map.jpg
"""
import json
import math
import random
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
ART = ROOT / "art-src"
W, H = 1800, 1100


def blob(size: int, seed: int, rough: float = 0.18) -> Image.Image:
    """A soft island-shaped mask: a circle with a wobbly coastline."""
    rnd = random.Random(seed)
    waves = [(rnd.randint(2, 7), rnd.uniform(0, 6.28), rnd.uniform(.3, 1)) for _ in range(5)]
    pts = []
    for i in range(240):
        t = i / 240 * 2 * math.pi
        r = 1 + rough * sum(a * math.sin(k * t + p) for k, p, a in waves) / 2.5
        pts.append((size / 2 + math.cos(t) * r * size * .36, size / 2 + math.sin(t) * r * size * .36))
    m = Image.new("L", (size, size), 0)
    ImageDraw.Draw(m).polygon(pts, fill=255)
    return m


def main():
    hub = json.loads((ROOT / "worlds" / "hub.json").read_text())
    worlds = [json.loads((ROOT / "worlds" / f"{s}.json").read_text()) for s in hub["order"]]
    sea = Image.open(ART / "aerial-ocean.png").convert("RGB").resize((W, H), Image.LANCZOS)
    sea = sea.transpose(Image.FLIP_LEFT_RIGHT)  # moves the painted plane out from under an island
    # darken the sea a little so the islands lift off it
    sea = Image.blend(sea, Image.new("RGB", (W, H), (8, 22, 48)), .25)

    # the Deep Six trench: a dark hole with a faint warm glow at its heart
    dx, dy = (v / 100 for v in hub["deep_six_map"])
    hole = Image.new("L", (W, H), 0)
    ImageDraw.Draw(hole).ellipse((dx * W - 120, dy * H - 50, dx * W + 120, dy * H + 50), fill=245)
    hole = hole.filter(ImageFilter.GaussianBlur(28))
    sea.paste(Image.new("RGB", (W, H), (2, 4, 18)), (0, 0), hole)
    glow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(glow).ellipse((dx * W - 22, dy * H - 10, dx * W + 22, dy * H + 10), fill=150)
    sea.paste(Image.new("RGB", (W, H), (210, 90, 40)), (0, 0), glow.filter(ImageFilter.GaussianBlur(10)))
    rings = Image.new("L", (W, H), 0)
    rd = ImageDraw.Draw(rings)
    for k, a in ((1, 170), (2, 120), (3, 70)):
        rd.ellipse((dx * W - 70 * k - 40, dy * H - 28 * k - 16, dx * W + 70 * k + 40, dy * H + 28 * k + 16), outline=a, width=3)
    sea.paste(Image.new("RGB", (W, H), (72, 72, 232)), (0, 0), rings.filter(ImageFilter.GaussianBlur(1.2)))

    for i, w in enumerate(worlds):
        size = w.get("map_size", 330)
        x, y = w["map"]
        cx, cy = x / 100 * W, y / 100 * H
        land = Image.open(ART / f"{w['aerial']}.png").convert("RGB")
        land = land.resize((size, size), Image.LANCZOS)
        m = blob(size, 40 + i)
        # shallows: a pale turquoise halo around the coast
        halo = m.filter(ImageFilter.MaxFilter(31)).filter(ImageFilter.GaussianBlur(18))
        halo = halo.point(lambda v: int(v * .55))
        ox, oy = int(cx - size / 2), int(cy - size / 2)
        sea.paste(Image.new("RGB", (size, size), (110, 200, 190)), (ox, oy), halo)
        # a thin sand rim, then the land
        rim = m.filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(2))
        sea.paste(Image.new("RGB", (size, size), (226, 206, 160)), (ox, oy), rim)
        sea.paste(land, (ox, oy), m.filter(ImageFilter.GaussianBlur(1.5)))

    # the worlds still to come sit on the painting's own clouds; no fog drawn

    # a soft vignette
    v = Image.new("L", (W, H), 0)
    ImageDraw.Draw(v).ellipse((-W * .15, -H * .25, W * 1.15, H * 1.25), fill=255)
    v = ImageChops.invert(v.filter(ImageFilter.GaussianBlur(120))).point(lambda p: int(p * .7))
    sea.paste(Image.new("RGB", (W, H), (4, 4, 8)), (0, 0), v)

    out = ROOT / "site" / "assets" / "map.jpg"
    out.parent.mkdir(parents=True, exist_ok=True)
    sea.save(out, "JPEG", quality=84, optimize=True, progressive=True)
    print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
