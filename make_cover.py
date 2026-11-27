#!/usr/bin/env python3
"""Generate the Quantum-Discord-Bot cover pic: 2736x912 PNG.

Fresh cover for the full-template launch: Darion's house style — dark
grid background, bold title block on the left, a Discord-style chat
bubble on the right carrying the three chain orbs (Quantum, ETH,
Monad), chain chips and bot-command chips below the title. Pure PIL,
deterministic (fixed seed), no external assets.
"""
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 2736, 912
OUT = Path(__file__).resolve().parent / "assets" / "cover.png"

BLURPLE = (88, 101, 242)
CYAN = (0, 229, 255)
VIOLET = (160, 110, 255)
LIGHT = (140, 160, 255)


def font(size, bold=True):
    path = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
            else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def chip(draw, x, y, label, colour, fnt):
    tw = draw.textlength(label, font=fnt)
    draw.rounded_rectangle([x, y, x + tw + 52, y + 78], radius=16,
                           outline=colour, width=4, fill=(10, 18, 40))
    draw.text((x + 26, y + 17), label, font=fnt, fill=(255, 255, 255))
    return x + tw + 52 + 26


def main():
    rng = random.Random(20261127)
    img = Image.new("RGB", (W, H), (5, 8, 18))
    draw = ImageDraw.Draw(img, "RGBA")

    # dark grid
    for x in range(0, W, 76):
        draw.line([(x, 0), (x, H)], fill=(28, 40, 78, 110), width=2)
    for y in range(0, H, 76):
        draw.line([(0, y), (W, y)], fill=(28, 40, 78, 110), width=2)

    # sparse star field
    for _ in range(700):
        x, y = rng.uniform(0, W), rng.uniform(0, H)
        r = rng.choice([1, 1, 2])
        tone = rng.randint(110, 210)
        draw.ellipse([x - r, y - r, x + r, y + r],
                     fill=(tone - 25, tone - 5, tone, 160))

    # accent bars
    draw.rectangle([0, 0, W, 10], fill=BLURPLE)
    draw.rectangle([0, H - 10, W, H], fill=CYAN)

    # Discord-style chat bubble, right side, with the three chain orbs
    bx, by, bw, bh = 1830, 278, 780, 442
    draw.rounded_rectangle([bx, by, bx + bw, by + bh], radius=48,
                           fill=(16, 22, 46), outline=BLURPLE, width=6)
    draw.polygon([(bx + 90, by + bh), (bx + 90, by + bh + 64),
                  (bx + 190, by + bh)], fill=(16, 22, 46))
    draw.line([(bx + 90, by + bh + 64), (bx + 190, by + bh)],
              fill=BLURPLE, width=6)
    orbs = [(bx + 150, by + 172, 86, VIOLET, "Q"),
            (bx + 390, by + 172, 86, LIGHT, "E"),
            (bx + 630, by + 172, 86, CYAN, "M")]
    for cx, cy, r, col, letter in orbs:
        for rr, alpha in [(r + 42, 40), (r + 20, 70)]:
            draw.ellipse([cx - rr, cy - rr, cx + rr, cy + rr],
                         outline=col + (alpha,), width=5)
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
        lf = font(92)
        tw = draw.textlength(letter, font=lf)
        draw.text((cx - tw / 2, cy - 58), letter, font=lf, fill=(6, 10, 24))
    bf = font(40, bold=False)
    label = "one bot - three chains"
    tw = draw.textlength(label, font=bf)
    draw.text((bx + (bw - tw) / 2, by + bh - 76), label, font=bf,
              fill=(170, 190, 235))

    # Title block, left
    draw.text((104, 96), "QUANTUM-DISCORD-BOT", font=font(148),
              fill=(255, 255, 255))
    draw.text((110, 272), "Quantum x ETH x Monad - 15 Divisions, One Bot",
              font=font(62), fill=CYAN)
    draw.text((110, 362),
              "SIx Core  -  BB-Botx Hunt Layer  -  Gemini Argon 4 DECIDER",
              font=font(45, bold=False), fill=(198, 212, 255))

    # chain chips
    cf = font(42)
    x = chip(draw, 110, 492, "QUANTUM  x5", VIOLET, cf)
    x = chip(draw, x, 492, "ETHEREUM  x5", LIGHT, cf)
    x = chip(draw, x, 492, "MONAD  x5", CYAN, cf)

    # command chips
    x = 110
    for cmd in ("!quantum", "!eth", "!monad", "!cycle", "!checks"):
        x = chip(draw, x, 606, cmd, BLURPLE, cf)

    # bottom line
    draw.text((110, 786),
              "Offline deterministic core - O(1) routing - sha256 cycle "
              "receipt - by Darion Kellar",
              font=font(40, bold=False), fill=(150, 170, 220))

    OUT.parent.mkdir(parents=True, exist_ok=True)
    img.save(OUT)
    print(OUT, img.size)


if __name__ == "__main__":
    main()
