#!/usr/bin/env python3
"""draw.py — draws entry.png: the world news of Friday 27 November 2026 in one image.

A broadsheet front page in miniature, drawn with PIL primitives only (no photo, no
downloaded art): a serif masthead, six illustrated story panels, and a ticker of the
day's other headlines. The stories, all first reported on 27 Nov 2026 (a few of the
events happened late on 26 Nov and were confirmed and reported widely on the 27th,
the same convention as the previous day's entry):

  1. A drone strike on Kuwait kills two Italian technicians; Iran is blamed and denies it.
  2. An EU summit stalls: no budget deal, and a EUR 45bn Ukraine loan backed by 24 of 27.
  3. A Houthi strike on the Aramco refinery at Jazan kills one Nepali worker.
  4. Congo's Ebola outbreak passes 12,000 cases (12,021 cases, 5,904 deaths).
  5. The Karachi building-collapse toll reaches seven, with 14 still missing.
  6. New Zealand's parliament deadlocks at 65-65 after the final count.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (243, 238, 226)
INK = (24, 26, 30)
RED = (164, 38, 32)
BLUE = (38, 74, 120)
TEAL = (24, 104, 96)
GOLD = (176, 124, 32)
GREY = (96, 98, 102)
PANEL = (255, 253, 247)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANSB = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def F(path, size):
    return ImageFont.truetype(path, size)


def text_c(cx, y, s, font, fill=INK):
    d.text((cx, y), s, font=font, fill=fill, anchor="ma")


def wrap(s, font, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, 148], fill=INK)
text_c(W / 2, 18, "THE WORLD IN ONE DAY", F(SERIF, 58), (243, 238, 226))
d.line([36, 108, W - 36, 108], fill=GOLD, width=3)
text_c(W / 2, 116, "FRIDAY · 27 NOVEMBER 2026 · EVERY STORY FIRST REPORTED TODAY", F(SANSB, 19), (212, 190, 140))

# ---------------------------------------------------------------- icons
def drone(cx, cy, s, col=INK):
    for dx, dy in [(-1, -1), (1, -1), (-1, 1), (1, 1)]:
        x, y = cx + dx * s * 0.62, cy + dy * s * 0.42
        d.line([cx, cy, x, y], fill=col, width=max(3, s // 9))
        d.ellipse([x - s * 0.30, y - s * 0.13, x + s * 0.30, y + s * 0.13], outline=col, width=max(3, s // 9))
    d.rounded_rectangle([cx - s * 0.30, cy - s * 0.20, cx + s * 0.30, cy + s * 0.20], radius=s * 0.16, fill=col)
    d.polygon([(cx - s * 0.10, cy + s * 0.20), (cx + s * 0.10, cy + s * 0.20), (cx, cy + s * 0.44)], fill=RED)


def burst(cx, cy, s, col=RED):
    import math
    pts = []
    for i in range(16):
        r = s * (0.95 if i % 2 == 0 else 0.42)
        a = i * math.pi / 8
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=col)
    d.ellipse([cx - s * 0.22, cy - s * 0.22, cx + s * 0.22, cy + s * 0.22], fill=GOLD)


def flame(cx, cy, s, col=RED):
    d.polygon([(cx, cy - s), (cx + s * 0.52, cy + s * 0.28), (cx + s * 0.30, cy + s * 0.85),
               (cx - s * 0.30, cy + s * 0.85), (cx - s * 0.52, cy + s * 0.28)], fill=col)
    d.polygon([(cx, cy - s * 0.30), (cx + s * 0.26, cy + s * 0.30), (cx + s * 0.13, cy + s * 0.80),
               (cx - s * 0.13, cy + s * 0.80), (cx - s * 0.26, cy + s * 0.30)], fill=GOLD)


def columns(cx, cy, s, col=BLUE):
    d.polygon([(cx - s * 0.85, cy - s * 0.45), (cx + s * 0.85, cy - s * 0.45), (cx, cy - s * 0.95)], fill=col)
    d.rectangle([cx - s * 0.85, cy - s * 0.45, cx + s * 0.85, cy - s * 0.28], fill=col)
    for i in (-1, 0, 1):
        x = cx + i * s * 0.52
        d.rectangle([x - s * 0.10, cy - s * 0.28, x + s * 0.10, cy + s * 0.75], fill=col)
    d.rectangle([cx - s * 0.85, cy + s * 0.75, cx + s * 0.85, cy + s * 0.92], fill=col)


def shield_cross(cx, cy, s, col=TEAL):
    d.polygon([(cx, cy - s * 0.85), (cx + s * 0.68, cy - s * 0.55), (cx + s * 0.68, cy + s * 0.1),
               (cx, cy + s * 0.9), (cx - s * 0.68, cy + s * 0.1), (cx - s * 0.68, cy - s * 0.55)], outline=col, width=max(4, s // 7))
    d.rectangle([cx - s * 0.13, cy - s * 0.42, cx + s * 0.13, cy + s * 0.42], fill=RED)
    d.rectangle([cx - s * 0.38, cy - s * 0.13, cx + s * 0.38, cy + s * 0.13], fill=RED)


def crescent_ruin(cx, cy, s, col=INK):
    d.rectangle([cx - s * 0.8, cy + s * 0.55, cx + s * 0.85, cy + s * 0.7], fill=col)
    d.rectangle([cx - s * 0.75, cy - s * 0.1, cx - s * 0.3, cy + s * 0.55], outline=col, width=max(3, s // 8))
    d.rectangle([cx + s * 0.05, cy - s * 0.45, cx + s * 0.5, cy + s * 0.55], outline=col, width=max(3, s // 8))
    d.line([cx + s * 0.05, cy - s * 0.45, cx + s * 0.5, cy + s * 0.1], fill=RED, width=max(3, s // 8))
    burst(cx + s * 0.28, cy - s * 0.72, s * 0.34)


def balance(cx, cy, s, col=INK):
    d.line([cx, cy - s * 0.85, cx, cy + s * 0.75], fill=col, width=max(3, s // 8))
    d.line([cx - s * 0.8, cy - s * 0.5, cx + s * 0.8, cy - s * 0.5], fill=col, width=max(3, s // 8))
    for side in (-1, 1):
        px = cx + side * s * 0.8
        d.line([px, cy - s * 0.5, px - s * 0.3, cy + s * 0.15], fill=col, width=max(2, s // 10))
        d.line([px, cy - s * 0.5, px + s * 0.3, cy + s * 0.15], fill=col, width=max(2, s // 10))
        d.polygon([(px - s * 0.38, cy + s * 0.15), (px + s * 0.38, cy + s * 0.15), (px, cy + s * 0.55)], fill=col)
    d.rectangle([cx - s * 0.85, cy + s * 0.75, cx + s * 0.85, cy + s * 0.92], fill=col)


# ---------------------------------------------------------------- panels
STORIES = [
    ("KUWAIT", RED, drone, "Two Italians killed in drone strike on Kuwait",
     "Iran blamed and denies it; two more hurt. First European civilians killed in the Gulf war."),
    ("EUROPE", BLUE, columns, "EU summit stalls on budget and Ukraine loan",
     "A EUR 45bn Ukraine loan is backed by 24 of 27 states; budget talks resume 17-18 December."),
    ("SAUDI ARABIA", RED, burst, "Houthi strike on Aramco refinery kills one",
     "A Nepali worker dies at Jazan; part of the refinery halts as the Gulf war spreads."),
    ("CONGO", TEAL, shield_cross, "Congo Ebola outbreak passes 12,000 cases",
     "12,021 cases, 5,904 deaths — the second-largest outbreak on record."),
    ("KARACHI", INK, crescent_ruin, "Karachi collapse toll reaches seven",
     "Rescuers pull more bodies from the Baloch Colony rubble; 14 still missing."),
    ("NEW ZEALAND", BLUE, balance, "New Zealand parliament deadlocked 65-65",
     "The ruling coalition is one seat short of a majority; PM Luxon courts the Opportunity Party."),
]

GX, GY, GW, GH, GAP = 36, 168, 464, 238, 20
for i, (kicker, kcol, icon, head, sub) in enumerate(STORIES):
    x = GX + (i % 2) * (GW + GAP)
    y = GY + (i // 2) * (GH + GAP)
    d.rounded_rectangle([x, y, x + GW, y + GH], radius=14, fill=PANEL, outline=(210, 202, 182), width=2)
    d.rectangle([x, y, x + GW, y + 10], fill=kcol)
    d.text((x + 26, y + 26), kicker, font=F(SANSB, 17), fill=kcol)
    icon(x + 74, y + 118, 52)
    lines = wrap(head, F(SANSB, 27), GW - 176)
    ty = y + 58
    for ln in lines[:3]:
        d.text((x + 152, ty), ln, font=F(SANSB, 27), fill=INK)
        ty += 34
    sy = y + 168
    for ln in wrap(sub, F(SANS, 19), GW - 52)[:3]:
        d.text((x + 26, sy), ln, font=F(SANS, 19), fill=GREY)
        sy += 25

# ---------------------------------------------------------------- ticker
TY = GY + 3 * GH + 2 * GAP + 14
d.rectangle([0, TY, W, H], fill=INK)
text_c(W / 2, TY + 10, "ALSO TODAY", F(SANSB, 16), GOLD)
ticker = ("Brent oil near $98 as Hormuz attacks tighten supply  ·  Thanksgiving storm leaves thousands in the US east without power  ·  "
          "Kenya cult leader convicted over 123 deaths  ·  US Air Force cloud hacked, Reuters reports")
lines = wrap(ticker, F(SANS, 18), W - 120)
ty = TY + 40
for ln in lines:
    text_c(W / 2, ty, ln, F(SANS, 18), (226, 220, 204))
    ty += 24

img.save("entry.png")
print("saved entry.png", img.size)
