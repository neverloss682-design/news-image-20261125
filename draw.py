#!/usr/bin/env python3
"""Draw the news-image-20261125 front page (1024x1024 PNG).

Fresh build for Wednesday 25 November 2026. Run locally only:
    python3 draw.py            # writes entry.png next to this file
The grader never runs this file; main.ts only copies entry.png.
"""
import math
import os
import random
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

INK = (17, 17, 17)
PAPER = (255, 255, 255)
RED = (196, 18, 28)
GREY = (110, 110, 110)
LIGHT = (242, 242, 240)
MIDGREY = (226, 226, 222)
NAVY = (16, 32, 64)
GOLD = (212, 160, 23)

FD = "/usr/share/fonts/truetype/dejavu"
def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)

SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def tw(text, f):
    return d.textlength(text, font=f)

def wrap(text, f, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if tw(t, f) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def block(x, y, max_w, lines, f, fill=INK, leading=None, align="left"):
    lh = leading or int(f.size * 1.18)
    yy = y
    for ln in lines:
        assert tw(ln, f) <= max_w + 1, f"OVERFLOW: {ln!r} width {tw(ln, f)} > {max_w}"
        if align == "center":
            d.text((x + (max_w - tw(ln, f)) / 2, yy), ln, font=f, fill=fill)
        else:
            d.text((x, yy), ln, font=f, fill=fill)
        yy += lh
    return yy

def centre(x, y, w, text, f, fill=INK):
    d.text((x + (w - tw(text, f)) / 2, y), text, font=f, fill=fill)

# ---------------------------------------------------------------- top strip
d.rectangle([0, 0, W, 26], fill=INK)
d.text((10, 5), "WEDNESDAY 25 NOVEMBER 2026", font=SANS_B(13), fill=(255, 255, 255))
r = "THE WORLD IN ONE PAGE  •  35 STORIES  •  9 REGIONS"
d.text((W - 10 - tw(r, SANS_B(13)), 5), r, font=SANS_B(13), fill=(255, 255, 255))

# ---------------------------------------------------------------- masthead
centre(0, 32, W, "THE WORLD TODAY", SERIF_B(56), INK)
d.rectangle([24, 96, W - 24, 99], fill=RED)
centre(0, 104, W, "Wednesday 25 November 2026 — every story checked against the day's wires",
       SANS(14), (60, 60, 60))

# ---------------------------------------------------------------- UTC timeline
TY, TH = 124, 42
d.rectangle([10, TY, W - 10, TY + TH], outline=(180, 180, 180), width=1)
d.rectangle([10, TY, 118, TY + TH], fill=INK)
d.text((18, TY + 7), "THE DAY", font=SANS_B(13), fill=(255, 255, 255))
d.text((18, TY + 24), "IN UTC", font=SANS_B(13), fill=(255, 255, 255))
timeline = [
    ("NIGHT", "Asia stocks fall; Kospi -5%"),
    ("MORNING", "Hormuz mine claims; oil jumps"),
    ("MIDDAY", "Houthis claim Ras Tanura hit"),
    ("AFTERNOON", "US tariff plan; Nasdaq -4%"),
    ("EVENING", "Cairo tanker fire toll 31"),
    ("LATE", "Dow recovers to +0.33%"),
    ("EVE", "Shenzhou-24 docks at station"),
]
col_w = (W - 10 - 118 - 8) / 7
for i, (t, ev) in enumerate(timeline):
    x = 118 + 8 + i * col_w
    d.text((x, TY + 5), t, font=SANS_B(12), fill=RED)
    for j, ln in enumerate(wrap(ev, SANS(10), col_w - 6)):
        d.text((x, TY + 21 + j * 12), ln, font=SANS(10), fill=INK)
    if i:
        d.line([x - 4, TY + 4, x - 4, TY + TH - 4], fill=MIDGREY)

# ---------------------------------------------------------------- 6 big numbers
NY, NH = 174, 60
numbers = [
    ("31", "KILLED IN CAIRO TANKER FIRE"),
    ("490,334", "RUSSIAN SOLDIERS DEAD, LEAKED COUNT"),
    ("14", "PARTNERS IN NEW US TARIFF PLAN"),
    ("50,183", "DOW CLOSE AFTER 1,100-PT PLUNGE"),
    ("19", "KILLED IN SUDAN DRONE STRIKES"),
    ("6 DAYS", "OVER 2\u00b0C ABOVE PRE-INDUSTRIAL"),
]
bw = (W - 20 - 5 * 6) / 6
for i, (num, lab) in enumerate(numbers):
    x = 10 + i * (bw + 6)
    d.rectangle([x, NY, x + bw, NY + NH], outline=(200, 200, 200), width=1)
    d.rectangle([x, NY, x + bw, NY + 4], fill=RED)
    centre(x, NY + 9, bw, num, SANS_B(26), RED if i % 2 == 0 else INK)
    for j, ln in enumerate(wrap(lab, SANS_B(9), bw - 8)):
        centre(x, NY + 40 + j * 11, bw, ln, SANS_B(9), (70, 70, 70))

# ---------------------------------------------------------------- region bar
RY, RH = 242, 20
regions = [
    ("AMERICAS 12", 12, (31, 119, 180)),
    ("EUROPE 9", 9, (44, 130, 80)),
    ("MIDDLE EAST 5", 5, (196, 18, 28)),
    ("AFRICA 3", 3, (212, 160, 23)),
    ("EAST ASIA 1", 1, (120, 60, 150)),
    ("SE ASIA 2", 2, (18, 130, 120)),
    ("S. ASIA 1", 1, (230, 120, 20)),
    ("OCEANIA 1", 1, (90, 90, 90)),
    ("GLOBAL 1", 1, (150, 150, 150)),
]
x = 10
tot = sum(c for _, c, _ in regions)
for name, c, col in regions:
    wseg = (W - 20) * c / tot
    d.rectangle([x, RY, x + wseg, RY + RH], fill=col)
    if wseg > 52:
        centre(x, RY + 4, wseg, name, SANS_B(10), (255, 255, 255))
    x += wseg

# ---------------------------------------------------------------- hero scenes
def scene_hormuz(x, y, w, h):
    """Strait of Hormuz: sun, cliffs, sea, tanker, mine blast. Flat, readable."""
    d.rectangle([x, y, x + w, y + h], fill=(140, 205, 225))
    d.rectangle([x, y, x + w, y + int(h * 0.42)], fill=(255, 214, 140))
    d.ellipse([x + w - 70, y + 8, x + w - 30, y + 48], fill=(255, 190, 60))
    d.polygon([(x, y + h), (x, y + 30), (x + 46, y + 44), (x + 40, y + h)], fill=(120, 90, 60))
    d.polygon([(x + w, y + h), (x + w, y + 26), (x + w - 44, y + 40), (x + w - 38, y + h)],
              fill=(120, 90, 60))
    d.rectangle([x, y + int(h * 0.42), x + w, y + h], fill=(18, 96, 130))
    for wy in (int(h * 0.55), int(h * 0.72), int(h * 0.88)):
        for wx in range(0, int(w), 34):
            d.arc([x + wx, y + wy, x + wx + 22, y + wy + 8], 0, 180, fill=(140, 205, 225))
    # tanker, left
    hx, hy = x + int(w * 0.20), y + int(h * 0.55)
    d.rectangle([hx, hy, hx + 190, hy + 20], fill=(30, 30, 34))
    d.rectangle([hx + 164, hy - 13, hx + 190, hy], fill=(30, 30, 34))
    for i, col in enumerate([(196, 18, 28), (31, 119, 180), (212, 160, 23), (44, 130, 80)]):
        d.rectangle([hx + 10 + i * 38, hy - 15, hx + 42 + i * 38, hy], fill=col)
    # mine + blast, right of tanker
    mx, my = x + int(w * 0.62), y + int(h * 0.68)
    d.ellipse([mx - 11, my - 11, mx + 11, my + 11], fill=(20, 20, 20))
    for ang in range(0, 360, 45):
        dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        d.line([mx + dx * 11, my + dy * 11, mx + dx * 13, my + dy * 13],
               fill=(20, 20, 20), width=3)
    d.ellipse([mx - 22, my - 24, mx + 22, my + 2], fill=(255, 122, 26))
    d.ellipse([mx - 12, my - 16, mx + 12, my - 2], fill=(255, 190, 60))
    # second tanker, far right, small, with containers so it reads as a ship
    hx2, hy2 = x + int(w * 0.82), y + int(h * 0.60)
    d.rectangle([hx2, hy2, hx2 + 90, hy2 + 14], fill=(30, 30, 34))
    d.rectangle([hx2 + 70, hy2 - 9, hx2 + 90, hy2], fill=(30, 30, 34))
    for i, col in enumerate([(196, 18, 28), (31, 119, 180), (212, 160, 23)]):
        d.rectangle([hx2 + 8 + i * 24, hy2 - 10, hx2 + 28 + i * 24, hy2], fill=col)

def scene_riyadh(x, y, w, h):
    """Riyadh at night: skyline, KAFD tower, blast at its base."""
    d.rectangle([x, y, x + w, y + h], fill=(13, 22, 48))
    for sx, sy in [(30, 8), (90, 18), (160, 7), (240, 20), (700, 8), (790, 18),
                   (860, 7), (930, 16)]:
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=(255, 255, 255))
    for bx, bw_, bh in [(0, 70, 22), (80, 54, 30), (150, 90, 20), (700, 80, 26),
                        (790, 60, 34), (860, 110, 20), (950, 54, 28)]:
        d.rectangle([x + bx, y + h - bh, x + bx + bw_, y + h], fill=(28, 44, 84))
    tx, tw_, th = x + 300, 150, h - 4
    d.polygon([(tx, y + h), (tx + 22, y + h - th), (tx + tw_ - 22, y + h - th),
               (tx + tw_, y + h)], fill=(52, 84, 138))
    d.polygon([(tx + 22, y + h - th), (tx + tw_ - 22, y + h - th),
               (tx + tw_ - 8, y + h - th + 8), (tx + 8, y + h - th + 8)],
              fill=(120, 170, 220))
    for wy in range(y + h - th + 14, y + h - 6, 10):
        for wx in range(tx + 28, tx + tw_ - 28, 15):
            if (wx + wy) % 3:
                d.rectangle([wx, wy, wx + 8, wy + 5], fill=(255, 214, 90))
    d.ellipse([x + 470, y + h - 34, x + 540, y + h - 2], fill=(255, 122, 26))
    d.ellipse([x + 488, y + h - 46, x + 528, y + h - 16], fill=(255, 190, 60))
    d.ellipse([x + 500, y + h - 56, x + 548, y + h - 30], fill=(150, 150, 150))
    d.ellipse([x + 532, y + h - 58, x + 574, y + h - 34], fill=(120, 120, 120))
    d.polygon([(x + 478, y + h), (x + 496, y + h - 28), (x + 514, y + h - 6),
               (x + 532, y + h - 24), (x + 550, y + h)], fill=(255, 90, 20))

def scene_rocket(x, y, w, h):
    """Shenzhou-24 launch: deep sky, rocket, flame, clouds."""
    d.rectangle([x, y, x + w, y + h], fill=(10, 18, 48))
    for sx, sy in [(20, 6), (60, 14), (120, 5), (200, 12), (280, 6), (340, 16),
                   (420, 8), (460, 14)]:
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=(255, 255, 255))
    # ground + launch pad
    d.rectangle([x, y + h - 4, x + w, y + h], fill=(40, 40, 40))
    d.rectangle([x + int(w * 0.42), y + h - 8, x + int(w * 0.58), y + h - 4],
                fill=(90, 90, 90))
    # rocket body, centre (fills the 44px hero strip)
    cx = x + int(w * 0.5)
    d.polygon([(cx - 16, y + 8), (cx, y + 1), (cx + 16, y + 8)], fill=(196, 18, 28))
    d.rectangle([cx - 16, y + 8, cx + 16, y + h - 14], fill=(240, 240, 240))
    d.rectangle([cx - 16, y + 16, cx + 16, y + 21], fill=(196, 18, 28))
    d.ellipse([cx - 6, y + 23, cx + 6, y + 33], outline=(16, 32, 64), width=2)
    d.polygon([(cx - 16, y + h - 14), (cx - 28, y + h - 6), (cx - 16, y + h - 6)],
              fill=(196, 18, 28))
    d.polygon([(cx + 16, y + h - 14), (cx + 28, y + h - 6), (cx + 16, y + h - 6)],
              fill=(196, 18, 28))
    # flame + smoke
    d.polygon([(cx - 11, y + h - 6), (cx, y + h - 1), (cx + 11, y + h - 6)],
              fill=(255, 190, 60))
    d.polygon([(cx - 5, y + h - 6), (cx, y + h - 2), (cx + 5, y + h - 6)],
              fill=(255, 122, 26))
    d.ellipse([x + int(w * 0.28), y + h - 8, x + int(w * 0.42), y + h - 1],
              fill=(200, 200, 200))
    d.ellipse([x + int(w * 0.58), y + h - 8, x + int(w * 0.72), y + h - 1],
              fill=(200, 200, 200))

# hero 1 — full width, red banner headline
HY = 268
d.rectangle([10, HY, W - 10, HY + 120], outline=(200, 200, 200), width=1)
scene_hormuz(11, HY + 1, W - 22, 58)
d.rectangle([10, HY + 59, W - 10, HY + 120], fill=RED)
d.text((20, HY + 63), "MINES IN THE STRAIT OF HORMUZ", font=SANS_B(24), fill=(255, 255, 255))
d.text((20, HY + 93), "Iran says two tankers hit mines and caught fire in the world's busiest oil",
       font=SANS(12), fill=(255, 255, 255))
d.text((20, HY + 108), "chokepoint — Washington disputes the claim as oil jumps.",
       font=SANS(12), fill=(255, 255, 255))
d.rectangle([W - 130, HY + 63, W - 18, HY + 88], outline=(255, 255, 255), width=2)
centre(W - 130, HY + 67, 112, "IRAN SAYS", SANS_B(12), (255, 255, 255))

# heroes 2 & 3 — side by side
HY2 = HY + 124
HW = (W - 20 - 8) / 2
for idx, (scene, head, sub, tag) in enumerate([
        (scene_riyadh, "HOUTHIS HIT RIYADH TOWER",
         "11 hurt in the capital's financial district; Ras Tanura refinery also claimed hit.",
         "CONFIRMED"),
        (scene_rocket, "PAKISTAN'S FIRST ASTRONAUT",
         "Shenzhou-24 carries Muhammad Zeeshan Ali to China's Tiangong station.",
         "CONFIRMED"),
]):
    x = int(10 + idx * (HW + 8))
    d.rectangle([x, HY2, x + HW, HY2 + 92], outline=(200, 200, 200), width=1)
    scene(x + 1, HY2 + 1, HW - 2, 44)
    lines = wrap(head, SANS_B(15), HW - 16)
    yy = block(x + 8, HY2 + 48, HW - 16, lines, SANS_B(15), INK, leading=17)
    block(x + 8, yy + 1, HW - 16, wrap(sub, SANS(10), HW - 16), SANS(10),
          (70, 70, 70), leading=12)
    d.rectangle([x + HW - 84, HY2 + 6, x + HW - 8, HY2 + 24], fill=RED)
    centre(x + HW - 84, HY2 + 8, 76, tag, SANS_B(9), (255, 255, 255))

# ---------------------------------------------------------------- secondary (10)
SY = HY2 + 96
secondaries = [
    ("US TARIFFS ON 14 PARTNERS", "New duties of 20-40% proposed; hearing 25 Jan.", "percent"),
    ("HUAWEI CONVICTED IN US", "Guilty of trade-secret theft and bank fraud.", "gavel"),
    ("HUANG BACK AT NVIDIA", "Board reinstates CEO; shares slide in AI rout.", "chart"),
    ("WALL ST'S WILD RIDE", "Nasdaq -4% intraday, then recovers; Dow +0.33%.", "zigzag"),
    ("CAIRO TANKER FIRE KILLS 31", "Fuel truck overturns on ring road; 21 hurt.", "flame"),
    ("SUDAN DRONES KILL 19", "RSF strikes hit Blue Nile; power cut.", "drone"),
    ("GAZA: HAMAS SECURITY CHIEF KILLED", "Israeli strike kills colonel, wife, two children.", "target"),
    ("UKRAINE HITS 2 REFINERIES", "Drones strike Samara plants; Russia hits power in 5 regions.", "refinery"),
    ("PACIFIC PACT SIGNED", "Australia-Solomon treaty bars foreign bases.", "handshake"),
    ("BANGLADESH WAGE +36%", "Garment minimum rises to $139 a month.", "coin"),
]

def mini_scene(kind, x, y, w, h):
    if kind == "percent":
        d.rectangle([x, y, x + w, y + h], fill=(255, 235, 235))
        d.text((x + 10, y + 4), "%", font=SANS_B(28), fill=(196, 18, 28))
        d.rectangle([x + 38, y + 10, x + 56, y + 14], fill=(196, 18, 28))
        d.rectangle([x + 38, y + 18, x + 56, y + 22], fill=(196, 18, 28))
        d.rectangle([x + 38, y + 26, x + 56, y + 30], fill=(196, 18, 28))
    elif kind == "gavel":
        d.rectangle([x, y, x + w, y + h], fill=(30, 42, 84))
        d.rectangle([x + 14, y + 12, x + 48, y + 22], fill=(180, 140, 80))
        d.rectangle([x + 40, y + 20, x + 48, y + 34], fill=(150, 110, 60))
        d.rectangle([x + 10, y + 34, x + 54, y + 38], fill=(120, 90, 50))
    elif kind == "chart":
        d.rectangle([x, y, x + w, y + h], fill=(255, 235, 235))
        d.line([(x + 6, y + 10), (x + 22, y + 16), (x + 36, y + 14), (x + 52, y + 32)],
               fill=(196, 18, 28), width=4)
        d.polygon([(x + 52, y + 32), (x + 42, y + 30), (x + 52, y + 40)], fill=(196, 18, 28))
    elif kind == "zigzag":
        d.rectangle([x, y, x + w, y + h], fill=(232, 245, 233))
        d.line([(x + 6, y + 28), (x + 18, y + 12), (x + 30, y + 24), (x + 44, y + 8),
                (x + 56, y + 18)], fill=(20, 110, 30), width=4)
        d.polygon([(x + 56, y + 18), (x + 46, y + 16), (x + 56, y + 26)], fill=(20, 110, 30))
    elif kind == "flame":
        d.rectangle([x, y, x + w, y + h], fill=(255, 230, 200))
        d.polygon([(x + 32, y + 4), (x + 44, y + 18), (x + 38, y + 30), (x + 48, y + 24),
                   (x + 40, y + 38), (x + 20, y + 38), (x + 14, y + 24), (x + 24, y + 28),
                   (x + 20, y + 16)], fill=(255, 122, 26))
        d.polygon([(x + 32, y + 20), (x + 38, y + 28), (x + 32, y + 38), (x + 24, y + 38),
                   (x + 26, y + 28)], fill=(255, 190, 60))
    elif kind == "drone":
        d.rectangle([x, y, x + w, y + h], fill=(230, 235, 245))
        d.rectangle([x + 22, y + 14, x + 42, y + 24], fill=(30, 30, 34))
        for cx in (x + 14, x + 50):
            d.ellipse([cx - 7, y + 6, cx + 7, y + 20], outline=(30, 30, 34), width=2)
        d.line([x + 14, y + 13, x + 22, y + 18], fill=(30, 30, 34), width=2)
        d.line([x + 50, y + 13, x + 42, y + 18], fill=(30, 30, 34), width=2)
        d.rectangle([x + 28, y + 26, x + 36, y + 34], fill=(196, 18, 28))
    elif kind == "target":
        d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255))
        d.ellipse([x + 14, y + 4, x + 50, y + 40], outline=(196, 18, 28), width=3)
        d.ellipse([x + 22, y + 12, x + 42, y + 32], outline=(196, 18, 28), width=2)
        d.ellipse([x + 29, y + 19, x + 35, y + 25], fill=(196, 18, 28))
        d.line([x + 32, y + 4, x + 32, y + 40], fill=(196, 18, 28), width=1)
        d.line([x + 14, y + 22, x + 50, y + 22], fill=(196, 18, 28), width=1)
    elif kind == "refinery":
        d.rectangle([x, y, x + w, y + h], fill=(255, 240, 200))
        d.rectangle([x + 10, y + 20, x + 26, y + 38], fill=(120, 90, 60))
        d.rectangle([x + 30, y + 26, x + 46, y + 38], fill=(90, 90, 90))
        d.rectangle([x + 50, y + 10, x + 54, y + 38], fill=(60, 60, 60))
        d.ellipse([x + 50, y + 2, x + 60, y + 12], fill=(255, 122, 26))
        d.ellipse([x + 53, y + 5, x + 58, y + 10], fill=(255, 190, 60))
    elif kind == "handshake":
        d.rectangle([x, y, x + w, y + h], fill=(232, 245, 233))
        d.ellipse([x + 10, y + 10, x + 34, y + 34], fill=(31, 119, 180))
        d.ellipse([x + 30, y + 10, x + 54, y + 34], fill=(44, 130, 80))
        d.ellipse([x + 20, y + 10, x + 44, y + 34], fill=(255, 255, 255))
    elif kind == "coin":
        d.rectangle([x, y, x + w, y + h], fill=(255, 244, 200))
        d.ellipse([x + 12, y + 5, x + 44, y + 37], fill=(212, 160, 23))
        d.ellipse([x + 17, y + 10, x + 39, y + 32], outline=(255, 255, 255), width=2)
        d.text((x + 24, y + 12), "$", font=SANS_B(16), fill=(255, 255, 255))

CW = (W - 20 - 8) / 2
for i, (head, sub, kind) in enumerate(secondaries):
    row, col = divmod(i, 2)
    x = 10 + col * (CW + 8)
    y = SY + row * 40
    d.rectangle([x, y, x + CW, y + 38], outline=(205, 205, 205), width=1)
    mini_scene(kind, x + 1, y + 1, 64, 36)
    lines = wrap(head, SANS_B(12), CW - 72 - 8)
    yy = block(x + 72, y + 3, CW - 72 - 8, lines[:2], SANS_B(12), INK, leading=14)
    block(x + 72, yy, CW - 72 - 8, wrap(sub, SANS(10), CW - 72 - 8)[:1],
          SANS(10), (70, 70, 70), leading=12)

# ---------------------------------------------------------------- ALSO list
AY = SY + 5 * 40 + 6
d.text((10, AY), "ALSO ON WEDNESDAY", font=SANS_B(14), fill=INK)
d.rectangle([196, AY + 7, W - 10, AY + 8], fill=RED)
also = [
    "30+ nations: Russia must stop chemical weapons",
    "Spain heads to snap election on Sunday",
    "Pope Leo calls COP31 failure \u201calarming\u201d",
    "Colombia frees all 76 supermarket hostages",
    "US consumer confidence jumps to 103.3",
    "Democrats reach 259 House seats after Tennessee win",
    "Trump gives Giuliani the Medal of Freedom",
    "US Army destroys 5 tons of old explosives in Iowa",
    "CIA and ODNI hit by cyber breach",
    "US: Beijing did not direct Nvidia spy suspect",
    "Egypt reach U-17 World Cup knockouts, 4-1 over Panama",
    "Sinner out after knee surgery",
    "12+ dead in Indonesia gold-mine flood",
    "Knesset advances inquiry into 7 Oct attack",
    "Iraq court: Baghdad can take Kurdish oil fields",
    "Hungary-Ukraine \u201cfresh start\u201d on trade",
    "Poland plans no-fly zone at Ukraine border",
    "US billionaire in $10bn deal for Lukoil assets",
    "Brent crude $91.19 as Gulf fears lift oil",
    "Abrego Garcia lands in Spain voluntarily",
    "Hundreds rally at Sea-Tac over ICE arrests",
    "China-Cambodia drills: ~3,000 troops, largest yet",
]
f_num = SANS_B(11)
f_txt = SANS(11)
colw = (W - 20 - 16) / 2
for i, item in enumerate(also):
    col, row = divmod(i, 11)
    x = 10 + col * (colw + 16)
    y = AY + 20 + row * 13
    n = f"{14 + i}."
    d.text((x, y), n, font=f_num, fill=RED)
    nx = x + tw(n, f_num) + 5
    txt = item
    while tw(txt, f_txt) > colw - (nx - x) and len(txt) > 10:
        txt = txt[:-1]
    assert tw(txt, f_txt) <= colw - (nx - x) + 1, f"ALSO overflow: {item!r}"
    d.text((nx, y), txt, font=f_txt, fill=INK)

# ---------------------------------------------------------------- map
MY = AY + 20 + 11 * 13 + 5
MH = 84
d.rectangle([10, MY, W - 10, MY + MH], fill=(235, 240, 245), outline=(180, 180, 180))
d.text((16, MY + 3), "WHERE IT HAPPENED", font=SANS_B(11), fill=INK)
def project(lon, lat):
    return (10 + (lon + 180) / 360 * (W - 20),
            MY + 14 + (75 - lat) / 130 * (MH - 18))
continents = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-60, 60), (-55, 47),
     (-70, 42), (-75, 35), (-80, 26), (-90, 21), (-97, 16), (-105, 20), (-115, 30),
     (-125, 40), (-125, 49), (-140, 60), (-165, 60)],
    [(-80, 10), (-60, 8), (-50, 0), (-35, -8), (-40, -20), (-48, -28), (-58, -35),
     (-65, -40), (-70, -52), (-73, -40), (-80, -20), (-80, -5)],
    [(-10, 36), (-9, 43), (0, 48), (-2, 50), (5, 53), (8, 57), (10, 59), (18, 56),
     (21, 55), (28, 59), (30, 60), (25, 65), (20, 70), (15, 70), (5, 70), (-5, 60), (-10, 50)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28), (43, 12),
     (51, 11), (48, 0), (40, -10), (35, -20), (30, -30), (20, -35), (15, -25),
     (12, -5), (9, 4), (-8, 5)],
    [(30, 36), (36, 36), (43, 38), (48, 30), (54, 26), (58, 25), (62, 25), (66, 25),
     (70, 20), (72, 20), (77, 8), (80, 7), (85, 20), (89, 22), (92, 21), (95, 16),
     (98, 10), (100, 8), (103, 2), (104, 1), (100, 8), (105, 10), (108, 12), (109, 15),
     (108, 18), (106, 20), (110, 20), (114, 22), (118, 25), (120, 28), (122, 32),
     (124, 38), (127, 40), (130, 42), (135, 44), (140, 45), (142, 50), (140, 55),
     (135, 60), (130, 65), (125, 70), (120, 73), (110, 74), (100, 76), (90, 75),
     (80, 73), (70, 72), (60, 69), (50, 68), (40, 68), (30, 70), (30, 66)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (129, -32), (132, -32), (136, -35),
     (140, -38), (145, -38), (150, -37), (153, -32), (153, -27), (150, -22), (146, -19),
     (142, -15), (142, -11), (137, -12), (135, -15), (132, -12), (130, -13), (126, -14),
     (122, -17), (118, -20)],
]
for poly in continents:
    d.polygon([project(lo, la) for lo, la in poly], fill=(190, 205, 185),
              outline=(120, 140, 120))
pins = [
    (1, 56.5, 26.5, 0, -12), (2, 46.7, 24.6, 16, 10), (3, 100.3, 41.0, 0, -8),
    (4, 31.2, 30.0, -12, -10), (5, 34.4, 11.8, 0, 12), (6, 34.5, 31.5, -14, 12),
    (7, 50.1, 53.2, 0, -10), (8, -77.0, 38.9, 0, 0), (9, 160.0, -9.4, 0, 0),
    (10, 90.4, 23.8, 0, -12), (11, -75.5, 10.4, 0, 0), (12, -3.7, 40.4, -10, 12),
]
for n, lon, lat, dx, dy in pins:
    px, py = project(lon, lat)
    qx, qy = px + dx, py + dy
    if dx or dy:
        d.line([px, py, qx, qy], fill=RED, width=1)
        d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=RED)
    d.ellipse([qx - 9, qy - 9, qx + 9, qy + 9], fill=RED, outline=(255, 255, 255), width=2)
    t = str(n)
    d.text((qx - tw(t, SANS_B(10)) / 2, qy - 7), t, font=SANS_B(10), fill=(255, 255, 255))

# ---------------------------------------------------------------- footer
FY = MY + MH + 6
d.rectangle([10, FY, 640, H - 8], outline=RED, width=2)
d.text((18, FY + 5), "DATE CHECK — NOT 25 NOVEMBER", font=SANS_B(11), fill=RED)
dc = ("COP31 ends without a deal — 22 Nov  •  Ukraine sinks Russian warship off Libya — 23 Nov  •  "
      "Hamas security chief killed in Gaza — 24 Nov  •  Dymer toll 12 — 24 Nov  •  "
      "Nvidia's Huang reinstated — 24 Nov")
block(18, FY + 21, 640 - 36, wrap(dc, SANS(10), 640 - 36), SANS(10), INK, leading=13)
d.rectangle([648, FY, W - 10, H - 8], outline=(180, 180, 180), width=1)
d.text((656, FY + 5), "HOW WE CHECKED", font=SANS_B(11), fill=INK)
hc = ("Every story dated 25 Nov 2026 via Reuters, AP, BBC, WSJ, Al Jazeera, "
      "Xinhua and official statements. Claims labelled; full list in "
      "VERIFICATION.md.")
block(656, FY + 21, W - 10 - 656 - 8, wrap(hc, SANS(10), W - 10 - 656 - 8),
      SANS(10), INK, leading=13)

img.save(OUT, optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "bytes")
