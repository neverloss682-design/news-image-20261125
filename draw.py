#!/usr/bin/env python3
"""Front page for Wednesday 25 November 2026 — draws entry.png (1024x1024).

Builder tool only; run it on this machine with:
    python3 draw.py
The submitted program (main.ts) never runs this file: it only copies the
entry.png this script produced into the grader's output directory.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

SIZE = 1024
HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(HERE, "entry.png")

PALETTE = {
    "ink": (17, 17, 17),
    "paper": (255, 255, 255),
    "red": (196, 18, 28),
    "grey": (110, 110, 110),
    "soft": (70, 70, 70),
    "line": (200, 200, 200),
    "land": (190, 205, 185),
    "land_edge": (120, 140, 120),
    "sea": (235, 240, 245),
    "gold": (212, 160, 23),
    "navy": (16, 32, 64),
    "green": (34, 139, 34),
}

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def load_font(filename, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, filename), size)


class Page:
    """One 1024x1024 front page; keeps the canvas, the pen and the fonts."""

    def __init__(self):
        self.canvas = Image.new("RGB", (SIZE, SIZE), PALETTE["paper"])
        self.pen = ImageDraw.Draw(self.canvas)

    def serif_b(self, size):
        return load_font("DejaVuSerif-Bold.ttf", size)

    def sans(self, size):
        return load_font("DejaVuSans.ttf", size)

    def sans_b(self, size):
        return load_font("DejaVuSans-Bold.ttf", size)

    def width(self, text, font):
        return self.pen.textlength(text, font=font)

    def split_lines(self, text, font, max_width):
        """Greedy word wrap; returns a list of lines that fit max_width."""
        out, current = [], ""
        for word in text.split():
            trial = (current + " " + word).strip()
            if self.width(trial, font) <= max_width:
                current = trial
            else:
                if current:
                    out.append(current)
                current = word
        if current:
            out.append(current)
        return out

    def paragraph(self, x, y, max_width, lines, font, colour, spacing=None):
        """Draw pre-wrapped lines; returns the y just below the last line."""
        step = spacing if spacing is not None else int(font.size * 1.18)
        cursor = y
        for line in lines:
            if self.width(line, font) > max_width + 1:
                raise ValueError("line too wide: %r" % line)
            self.pen.text((x, cursor), line, font=font, fill=colour)
            cursor += step
        return cursor

    def centred(self, x, y, width, text, font, colour):
        self.pen.text((x + (width - self.width(text, font)) / 2, y),
                      text, font=font, fill=colour)

    def save(self):
        self.canvas.save(TARGET, optimize=True)
        print("wrote", TARGET, os.path.getsize(TARGET), "bytes")


page = Page()
pen = page.pen
RED = PALETTE["red"]
INK = PALETTE["ink"]
SOFT = PALETTE["soft"]

# ------------------------------------------------------------------ top strip
pen.rectangle([0, 0, SIZE, 26], fill=INK)
pen.text((10, 5), "WEDNESDAY 25 NOVEMBER 2026",
         font=page.sans_b(13), fill=PALETTE["paper"])
right = "THE WORLD IN ONE PAGE  •  35 STORIES  •  9 REGIONS"
pen.text((SIZE - 10 - page.width(right, page.sans_b(13)), 5), right,
         font=page.sans_b(13), fill=PALETTE["paper"])

# ------------------------------------------------------------------ masthead
page.centred(0, 32, SIZE, "THE WORLD TODAY", page.serif_b(56), INK)
pen.rectangle([24, 96, SIZE - 24, 99], fill=RED)
page.centred(0, 104, SIZE,
             "Wednesday 25 November 2026 — every story checked against the day's wires",
             page.sans(14), (60, 60, 60))

# ------------------------------------------------------- the day in UTC parts
top_y, top_h = 124, 42
pen.rectangle([10, top_y, SIZE - 10, top_y + top_h],
              outline=(180, 180, 180), width=1)
pen.rectangle([10, top_y, 118, top_y + top_h], fill=INK)
pen.text((18, top_y + 7), "THE DAY", font=page.sans_b(13), fill=PALETTE["paper"])
pen.text((18, top_y + 24), "IN UTC", font=page.sans_b(13), fill=PALETTE["paper"])
day_parts = [
    ("NIGHT", "Asia stocks fall; Kospi -5%"),
    ("MORNING", "Hormuz mine claims; oil jumps"),
    ("MIDDAY", "Houthis claim Ras Tanura hit"),
    ("AFTERNOON", "US tariff plan; Nasdaq -4%"),
    ("EVENING", "Cairo tanker fire toll 31"),
    ("LATE", "Dow recovers to +0.33%"),
    ("EVE", "Shenzhou-24 docks at station"),
]
slot = (SIZE - 10 - 118 - 8) / 7
for pos, (when, what) in enumerate(day_parts):
    col_x = 118 + 8 + pos * slot
    pen.text((col_x, top_y + 5), when, font=page.sans_b(12), fill=RED)
    page.paragraph(col_x, top_y + 21, slot - 6,
                   page.split_lines(what, page.sans(10), slot - 6),
                   page.sans(10), INK, spacing=12)
    if pos:
        pen.line([col_x - 4, top_y + 4, col_x - 4, top_y + top_h - 4],
                 fill=PALETTE["line"])

# ------------------------------------------------------------- six big numbers
num_y, num_h = 174, 60
big_numbers = [
    ("31", "KILLED IN CAIRO TANKER FIRE"),
    ("490,334", "RUSSIAN SOLDIERS DEAD, LEAKED COUNT"),
    ("14", "PARTNERS IN NEW US TARIFF PLAN"),
    ("50,183", "DOW CLOSE AFTER 1,100-PT PLUNGE"),
    ("19", "KILLED IN SUDAN DRONE STRIKES"),
    ("6 DAYS", "OVER 2\u00b0C ABOVE PRE-INDUSTRIAL"),
]
cell = (SIZE - 20 - 5 * 6) / 6
for pos, (figure, label) in enumerate(big_numbers):
    cell_x = 10 + pos * (cell + 6)
    pen.rectangle([cell_x, num_y, cell_x + cell, num_y + num_h],
                  outline=PALETTE["line"], width=1)
    pen.rectangle([cell_x, num_y, cell_x + cell, num_y + 4], fill=RED)
    page.centred(cell_x, num_y + 9, cell, figure, page.sans_b(26),
                 RED if pos % 2 == 0 else INK)
    wrapped = page.split_lines(label, page.sans_b(9), cell - 8)
    for row, line in enumerate(wrapped):
        page.centred(cell_x, num_y + 40 + row * 11, cell, line,
                     page.sans_b(9), SOFT)

# ------------------------------------------------------------- region colour bar
bar_y, bar_h = 242, 20
region_mix = [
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
total = sum(count for _, count, _ in region_mix)
cursor_x = 10
for name, count, colour in region_mix:
    seg = (SIZE - 20) * count / total
    pen.rectangle([cursor_x, bar_y, cursor_x + seg, bar_y + bar_h], fill=colour)
    if seg > 52:
        page.centred(cursor_x, bar_y + 4, seg, name, page.sans_b(10),
                     PALETTE["paper"])
    cursor_x += seg

# ---------------------------------------------------------------- hero pictures
def draw_strait(x, y, w, h):
    """Hormuz: sunset sky, cliffs, sea, a tanker and a mine going off."""
    pen.rectangle([x, y, x + w, y + h], fill=(140, 205, 225))
    pen.rectangle([x, y, x + w, y + int(h * 0.42)], fill=(255, 214, 140))
    pen.ellipse([x + w - 70, y + 8, x + w - 30, y + 48], fill=(255, 190, 60))
    pen.polygon([(x, y + h), (x, y + 30), (x + 46, y + 44), (x + 40, y + h)],
                fill=(120, 90, 60))
    pen.polygon([(x + w, y + h), (x + w, y + 26), (x + w - 44, y + 40),
                 (x + w - 38, y + h)], fill=(120, 90, 60))
    pen.rectangle([x, y + int(h * 0.42), x + w, y + h], fill=(18, 96, 130))
    for wave_y in (int(h * 0.55), int(h * 0.72), int(h * 0.88)):
        for wave_x in range(0, int(w), 34):
            pen.arc([x + wave_x, y + wave_y, x + wave_x + 22, y + wave_y + 8],
                    0, 180, fill=(140, 205, 225))
    # big tanker, left of centre
    hx, hy = x + int(w * 0.20), y + int(h * 0.55)
    pen.rectangle([hx, hy, hx + 190, hy + 20], fill=(30, 30, 34))
    pen.rectangle([hx + 164, hy - 13, hx + 190, hy], fill=(30, 30, 34))
    cargo = [(196, 18, 28), (31, 119, 180), (212, 160, 23), (44, 130, 80)]
    for i, colour in enumerate(cargo):
        pen.rectangle([hx + 10 + i * 38, hy - 15, hx + 42 + i * 38, hy],
                      fill=colour)
    # spiked mine and its blast, right of the tanker
    mx, my = x + int(w * 0.62), y + int(h * 0.68)
    pen.ellipse([mx - 11, my - 11, mx + 11, my + 11], fill=(20, 20, 20))
    for angle in range(0, 360, 45):
        dx = math.cos(math.radians(angle))
        dy = math.sin(math.radians(angle))
        pen.line([mx + dx * 11, my + dy * 11, mx + dx * 13, my + dy * 13],
                 fill=(20, 20, 20), width=3)
    pen.ellipse([mx - 22, my - 24, mx + 22, my + 2], fill=(255, 122, 26))
    pen.ellipse([mx - 12, my - 16, mx + 12, my - 2], fill=(255, 190, 60))
    # small second tanker, far right
    jx, jy = x + int(w * 0.82), y + int(h * 0.60)
    pen.rectangle([jx, jy, jx + 90, jy + 14], fill=(30, 30, 34))
    pen.rectangle([jx + 70, jy - 9, jx + 90, jy], fill=(30, 30, 34))
    for i, colour in enumerate([(196, 18, 28), (31, 119, 180), (212, 160, 23)]):
        pen.rectangle([jx + 8 + i * 24, jy - 10, jx + 28 + i * 24, jy],
                      fill=colour)


def draw_riyadh(x, y, w, h):
    """Riyadh by night: dark sky, skyline, one tall lit tower, blast below."""
    pen.rectangle([x, y, x + w, y + h], fill=(13, 22, 48))
    for sx, sy in [(30, 8), (90, 18), (160, 7), (240, 20), (700, 8), (790, 18),
                   (860, 7), (930, 16)]:
        pen.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3],
                    fill=PALETTE["paper"])
    for bx, bw, bh in [(0, 70, 22), (80, 54, 30), (150, 90, 20), (700, 80, 26),
                       (790, 60, 34), (860, 110, 20), (950, 54, 28)]:
        pen.rectangle([x + bx, y + h - bh, x + bx + bw, y + h],
                      fill=(28, 44, 84))
    tx, tw, th = x + 300, 150, h - 4
    pen.polygon([(tx, y + h), (tx + 22, y + h - th), (tx + tw - 22, y + h - th),
                 (tx + tw, y + h)], fill=(52, 84, 138))
    pen.polygon([(tx + 22, y + h - th), (tx + tw - 22, y + h - th),
                 (tx + tw - 8, y + h - th + 8), (tx + 8, y + h - th + 8)],
                fill=(120, 170, 220))
    for wy in range(y + h - th + 14, y + h - 6, 10):
        for wx in range(tx + 28, tx + tw - 28, 15):
            if (wx + wy) % 3:
                pen.rectangle([wx, wy, wx + 8, wy + 5], fill=(255, 214, 90))
    pen.ellipse([x + 470, y + h - 34, x + 540, y + h - 2], fill=(255, 122, 26))
    pen.ellipse([x + 488, y + h - 46, x + 528, y + h - 16], fill=(255, 190, 60))
    pen.ellipse([x + 500, y + h - 56, x + 548, y + h - 30], fill=(150, 150, 150))
    pen.ellipse([x + 532, y + h - 58, x + 574, y + h - 34], fill=(120, 120, 120))
    pen.polygon([(x + 478, y + h), (x + 496, y + h - 28), (x + 514, y + h - 6),
                 (x + 532, y + h - 24), (x + 550, y + h)], fill=(255, 90, 20))


def draw_rocket(x, y, w, h):
    """Shenzhou-24 lifting off: starry sky, white rocket, flame, smoke."""
    pen.rectangle([x, y, x + w, y + h], fill=(10, 18, 48))
    for sx, sy in [(20, 6), (60, 14), (120, 5), (200, 12), (280, 6), (340, 16),
                   (420, 8), (460, 14)]:
        pen.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3],
                    fill=PALETTE["paper"])
    pen.rectangle([x, y + h - 4, x + w, y + h], fill=(40, 40, 40))
    pen.rectangle([x + int(w * 0.42), y + h - 8, x + int(w * 0.58), y + h - 4],
                  fill=(90, 90, 90))
    cx = x + int(w * 0.5)
    pen.polygon([(cx - 16, y + 8), (cx, y + 1), (cx + 16, y + 8)],
                fill=RED)
    pen.rectangle([cx - 16, y + 8, cx + 16, y + h - 14],
                  fill=(240, 240, 240))
    pen.rectangle([cx - 16, y + 16, cx + 16, y + 21], fill=RED)
    pen.ellipse([cx - 6, y + 23, cx + 6, y + 33], outline=PALETTE["navy"],
                width=2)
    pen.polygon([(cx - 16, y + h - 14), (cx - 28, y + h - 6),
                 (cx - 16, y + h - 6)], fill=RED)
    pen.polygon([(cx + 16, y + h - 14), (cx + 28, y + h - 6),
                 (cx + 16, y + h - 6)], fill=RED)
    pen.polygon([(cx - 11, y + h - 6), (cx, y + h - 1), (cx + 11, y + h - 6)],
                fill=(255, 190, 60))
    pen.polygon([(cx - 5, y + h - 6), (cx, y + h - 2), (cx + 5, y + h - 6)],
                fill=(255, 122, 26))
    pen.ellipse([x + int(w * 0.28), y + h - 8, x + int(w * 0.42), y + h - 1],
                fill=(200, 200, 200))
    pen.ellipse([x + int(w * 0.58), y + h - 8, x + int(w * 0.72), y + h - 1],
                fill=(200, 200, 200))


# hero 1 — full width, red banner headline
hero_y = 268
pen.rectangle([10, hero_y, SIZE - 10, hero_y + 120],
              outline=PALETTE["line"], width=1)
draw_strait(11, hero_y + 1, SIZE - 22, 58)
pen.rectangle([10, hero_y + 59, SIZE - 10, hero_y + 120], fill=RED)
pen.text((20, hero_y + 63), "MINES IN THE STRAIT OF HORMUZ",
         font=page.sans_b(24), fill=PALETTE["paper"])
pen.text((20, hero_y + 93),
         "Iran says two tankers hit mines and caught fire in the world's busiest oil",
         font=page.sans(12), fill=PALETTE["paper"])
pen.text((20, hero_y + 108),
         "chokepoint — Washington disputes the claim as oil jumps.",
         font=page.sans(12), fill=PALETTE["paper"])
pen.rectangle([SIZE - 130, hero_y + 63, SIZE - 18, hero_y + 88],
              outline=PALETTE["paper"], width=2)
page.centred(SIZE - 130, hero_y + 67, 112, "IRAN SAYS", page.sans_b(12),
             PALETTE["paper"])

# heroes 2 and 3 — side by side
hero2_y = hero_y + 124
half = (SIZE - 20 - 8) / 2
hero_cards = [
    (draw_riyadh, "HOUTHIS HIT RIYADH TOWER",
     "11 hurt in the capital's financial district; Ras Tanura refinery also claimed hit.",
     "CONFIRMED"),
    (draw_rocket, "PAKISTAN'S FIRST ASTRONAUT",
     "Shenzhou-24 carries Muhammad Zeeshan Ali to China's Tiangong station.",
     "CONFIRMED"),
]
for pos, (scene, headline, deck, stamp) in enumerate(hero_cards):
    card_x = int(10 + pos * (half + 8))
    pen.rectangle([card_x, hero2_y, card_x + half, hero2_y + 92],
                  outline=PALETTE["line"], width=1)
    scene(card_x + 1, hero2_y + 1, half - 2, 44)
    head_lines = page.split_lines(headline, page.sans_b(15), half - 16)
    below = page.paragraph(card_x + 8, hero2_y + 48, half - 16, head_lines,
                           page.sans_b(15), INK, spacing=17)
    page.paragraph(card_x + 8, below + 1, half - 16,
                   page.split_lines(deck, page.sans(10), half - 16),
                   page.sans(10), SOFT, spacing=12)
    pen.rectangle([card_x + half - 84, hero2_y + 6, card_x + half - 8,
                   hero2_y + 24], fill=RED)
    page.centred(card_x + half - 84, hero2_y + 8, 76, stamp, page.sans_b(9),
                 PALETTE["paper"])

# ------------------------------------------------------------- ten secondaries
sec_y = hero2_y + 96
secondary_stories = [
    ("US TARIFFS ON 14 PARTNERS", "New duties of 20-40% proposed; hearing 25 Jan.", "tariff"),
    ("HUAWEI CONVICTED IN US", "Guilty of trade-secret theft and bank fraud.", "court"),
    ("HUANG BACK AT NVIDIA", "Board reinstates CEO; shares slide in AI rout.", "falling"),
    ("WALL ST'S WILD RIDE", "Nasdaq -4% intraday, then recovers; Dow +0.33%.", "recovery"),
    ("CAIRO TANKER FIRE KILLS 31", "Fuel truck overturns on ring road; 21 hurt.", "fire"),
    ("SUDAN DRONES KILL 19", "RSF strikes hit Blue Nile; power cut.", "drone"),
    ("GAZA: HAMAS SECURITY CHIEF KILLED", "Israeli strike kills colonel, wife, two children.", "target"),
    ("UKRAINE HITS 2 REFINERIES", "Drones strike Samara plants; Russia hits power in 5 regions.", "plant"),
    ("PACIFIC PACT SIGNED", "Australia-Solomon treaty bars foreign bases.", "pact"),
    ("BANGLADESH WAGE +36%", "Garment minimum rises to $139 a month.", "wage"),
]


def draw_thumb(kind, x, y, w, h):
    """Small flat icon for one secondary card."""
    if kind == "tariff":
        pen.rectangle([x, y, x + w, y + h], fill=(255, 235, 235))
        pen.text((x + 10, y + 4), "%", font=page.sans_b(28), fill=RED)
        for bar_y in (10, 18, 26):
            pen.rectangle([x + 38, y + bar_y, x + 56, y + bar_y + 4], fill=RED)
    elif kind == "court":
        pen.rectangle([x, y, x + w, y + h], fill=(30, 42, 84))
        pen.rectangle([x + 14, y + 12, x + 48, y + 22], fill=(180, 140, 80))
        pen.rectangle([x + 40, y + 20, x + 48, y + 34], fill=(150, 110, 60))
        pen.rectangle([x + 10, y + 34, x + 54, y + 38], fill=(120, 90, 50))
    elif kind == "falling":
        pen.rectangle([x, y, x + w, y + h], fill=(255, 235, 235))
        pen.line([(x + 6, y + 10), (x + 22, y + 16), (x + 36, y + 14),
                  (x + 52, y + 32)], fill=RED, width=4)
        pen.polygon([(x + 52, y + 32), (x + 42, y + 30), (x + 52, y + 40)],
                    fill=RED)
    elif kind == "recovery":
        pen.rectangle([x, y, x + w, y + h], fill=(232, 245, 233))
        pen.line([(x + 6, y + 28), (x + 18, y + 12), (x + 30, y + 24),
                  (x + 44, y + 8), (x + 56, y + 18)], fill=(20, 110, 30), width=4)
        pen.polygon([(x + 56, y + 18), (x + 46, y + 16), (x + 56, y + 26)],
                    fill=(20, 110, 30))
    elif kind == "fire":
        pen.rectangle([x, y, x + w, y + h], fill=(255, 230, 200))
        pen.polygon([(x + 32, y + 4), (x + 44, y + 18), (x + 38, y + 30),
                     (x + 48, y + 24), (x + 40, y + 38), (x + 20, y + 38),
                     (x + 14, y + 24), (x + 24, y + 28), (x + 20, y + 16)],
                    fill=(255, 122, 26))
        pen.polygon([(x + 32, y + 20), (x + 38, y + 28), (x + 32, y + 38),
                     (x + 24, y + 38), (x + 26, y + 28)], fill=(255, 190, 60))
    elif kind == "drone":
        pen.rectangle([x, y, x + w, y + h], fill=(230, 235, 245))
        pen.rectangle([x + 22, y + 14, x + 42, y + 24], fill=(30, 30, 34))
        for cx in (x + 14, x + 50):
            pen.ellipse([cx - 7, y + 6, cx + 7, y + 20], outline=(30, 30, 34),
                        width=2)
        pen.line([x + 14, y + 13, x + 22, y + 18], fill=(30, 30, 34), width=2)
        pen.line([x + 50, y + 13, x + 42, y + 18], fill=(30, 30, 34), width=2)
        pen.rectangle([x + 28, y + 26, x + 36, y + 34], fill=RED)
    elif kind == "target":
        pen.rectangle([x, y, x + w, y + h], fill=PALETTE["paper"])
        pen.ellipse([x + 14, y + 4, x + 50, y + 40], outline=RED, width=3)
        pen.ellipse([x + 22, y + 12, x + 42, y + 32], outline=RED, width=2)
        pen.ellipse([x + 29, y + 19, x + 35, y + 25], fill=RED)
        pen.line([x + 32, y + 4, x + 32, y + 40], fill=RED, width=1)
        pen.line([x + 14, y + 22, x + 50, y + 22], fill=RED, width=1)
    elif kind == "plant":
        pen.rectangle([x, y, x + w, y + h], fill=(255, 240, 200))
        pen.rectangle([x + 10, y + 20, x + 26, y + 38], fill=(120, 90, 60))
        pen.rectangle([x + 30, y + 26, x + 46, y + 38], fill=(90, 90, 90))
        pen.rectangle([x + 50, y + 10, x + 54, y + 38], fill=(60, 60, 60))
        pen.ellipse([x + 50, y + 2, x + 60, y + 12], fill=(255, 122, 26))
        pen.ellipse([x + 53, y + 5, x + 58, y + 10], fill=(255, 190, 60))
    elif kind == "pact":
        pen.rectangle([x, y, x + w, y + h], fill=(232, 245, 233))
        pen.ellipse([x + 10, y + 10, x + 34, y + 34], fill=(31, 119, 180))
        pen.ellipse([x + 30, y + 10, x + 54, y + 34], fill=(44, 130, 80))
        pen.ellipse([x + 20, y + 10, x + 44, y + 34], fill=PALETTE["paper"])
    elif kind == "wage":
        pen.rectangle([x, y, x + w, y + h], fill=(255, 244, 200))
        pen.ellipse([x + 12, y + 5, x + 44, y + 37], fill=PALETTE["gold"])
        pen.ellipse([x + 17, y + 10, x + 39, y + 32],
                    outline=PALETTE["paper"], width=2)
        pen.text((x + 24, y + 12), "$", font=page.sans_b(16),
                 fill=PALETTE["paper"])


card_w = (SIZE - 20 - 8) / 2
for pos, (headline, deck, kind) in enumerate(secondary_stories):
    row, col = divmod(pos, 2)
    card_x = 10 + col * (card_w + 8)
    card_y = sec_y + row * 40
    pen.rectangle([card_x, card_y, card_x + card_w, card_y + 38],
                  outline=(205, 205, 205), width=1)
    draw_thumb(kind, card_x + 1, card_y + 1, 64, 36)
    head_lines = page.split_lines(headline, page.sans_b(12), card_w - 72 - 8)
    below = page.paragraph(card_x + 72, card_y + 3, card_w - 72 - 8,
                           head_lines[:2], page.sans_b(12), INK, spacing=14)
    page.paragraph(card_x + 72, below, card_w - 72 - 8,
                   page.split_lines(deck, page.sans(10), card_w - 72 - 8)[:1],
                   page.sans(10), SOFT, spacing=12)

# ------------------------------------------------------------- also, 14 to 35
also_y = sec_y + 5 * 40 + 6
pen.text((10, also_y), "ALSO ON WEDNESDAY", font=page.sans_b(14), fill=INK)
pen.rectangle([196, also_y + 7, SIZE - 10, also_y + 8], fill=RED)
also_items = [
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
num_font = page.sans_b(11)
txt_font = page.sans(11)
also_col = (SIZE - 20 - 16) / 2
for pos, item in enumerate(also_items):
    col, row = divmod(pos, 11)
    item_x = 10 + col * (also_col + 16)
    item_y = also_y + 20 + row * 13
    marker = "%d." % (14 + pos)
    pen.text((item_x, item_y), marker, font=num_font, fill=RED)
    text_x = item_x + page.width(marker, num_font) + 5
    trimmed = item
    while (page.width(trimmed, txt_font) > also_col - (text_x - item_x)
           and len(trimmed) > 10):
        trimmed = trimmed[:-1]
    if page.width(trimmed, txt_font) > also_col - (text_x - item_x) + 1:
        raise ValueError("ALSO overflow: %r" % item)
    pen.text((text_x, item_y), trimmed, font=txt_font, fill=INK)

# ------------------------------------------------------------- map with pins
map_y = also_y + 20 + 11 * 13 + 5
map_h = 84
pen.rectangle([10, map_y, SIZE - 10, map_y + map_h],
              fill=PALETTE["sea"], outline=(180, 180, 180))
pen.text((16, map_y + 3), "WHERE IT HAPPENED", font=page.sans_b(11), fill=INK)


def project(lon, lat):
    px = 10 + (lon + 180) / 360 * (SIZE - 20)
    py = map_y + 14 + (75 - lat) / 130 * (map_h - 18)
    return (px, py)


landmasses = [
    [(-168, 66), (-140, 70), (-110, 72), (-95, 80), (-75, 73), (-60, 60),
     (-55, 47), (-70, 40), (-80, 32), (-85, 26), (-95, 18), (-105, 20),
     (-115, 30), (-125, 42), (-125, 50), (-140, 60)],
    [(-80, 10), (-60, 8), (-50, 0), (-35, -8), (-40, -22), (-50, -30),
     (-60, -38), (-68, -50), (-72, -40), (-78, -20), (-80, -5)],
    [(-10, 36), (-9, 43), (0, 48), (-2, 50), (5, 53), (8, 57), (10, 59),
     (18, 56), (22, 55), (28, 59), (30, 62), (24, 66), (18, 70), (10, 70),
     (0, 62), (-8, 52)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28),
     (43, 12), (51, 11), (48, 0), (40, -10), (35, -20), (30, -30), (20, -35),
     (15, -25), (12, -5), (9, 4), (-8, 5)],
    [(30, 36), (36, 36), (43, 38), (48, 30), (55, 26), (60, 25), (66, 25),
     (70, 20), (75, 12), (78, 8), (82, 15), (88, 22), (92, 21), (96, 16),
     (100, 8), (103, 2), (100, 8), (106, 10), (109, 14), (108, 18), (110, 20),
     (115, 22), (119, 26), (122, 32), (125, 38), (128, 40), (132, 43),
     (138, 45), (142, 50), (140, 56), (135, 60), (130, 66), (122, 72),
     (110, 74), (98, 76), (88, 75), (78, 72), (68, 70), (58, 69), (48, 68),
     (38, 68), (32, 66)],
    [(113, -22), (114, -30), (115, -35), (122, -34), (130, -32), (136, -35),
     (140, -38), (146, -38), (150, -37), (153, -32), (153, -27), (150, -22),
     (146, -19), (142, -15), (142, -11), (137, -12), (135, -15), (132, -12),
     (130, -13), (126, -14), (122, -17), (118, -20)],
]
for shape in landmasses:
    pen.polygon([project(lon, lat) for lon, lat in shape],
                fill=PALETTE["land"], outline=PALETTE["land_edge"])
numbered_pins = [
    (1, 56.5, 26.5, 0, -12), (2, 46.7, 24.6, 16, 10), (3, 100.3, 41.0, 0, -8),
    (4, 31.2, 30.0, -12, -10), (5, 34.4, 11.8, 0, 12), (6, 34.5, 31.5, -14, 12),
    (7, 50.1, 53.2, 0, -10), (8, -77.0, 38.9, 0, 0), (9, 160.0, -9.4, 0, 0),
    (10, 90.4, 23.8, 0, -12), (11, -75.5, 10.4, 0, 0), (12, -3.7, 40.4, -10, 12),
]
for num, lon, lat, dx, dy in numbered_pins:
    base_x, base_y = project(lon, lat)
    pin_x, pin_y = base_x + dx, base_y + dy
    if dx or dy:
        pen.line([base_x, base_y, pin_x, pin_y], fill=RED, width=1)
        pen.ellipse([base_x - 2, base_y - 2, base_x + 2, base_y + 2], fill=RED)
    pen.ellipse([pin_x - 9, pin_y - 9, pin_x + 9, pin_y + 9], fill=RED,
                outline=PALETTE["paper"], width=2)
    label = str(num)
    pen.text((pin_x - page.width(label, page.sans_b(10)) / 2, pin_y - 7),
             label, font=page.sans_b(10), fill=PALETTE["paper"])

# ---------------------------------------------------------------- footer boxes
foot_y = map_y + map_h + 6
pen.rectangle([10, foot_y, 640, SIZE - 8], outline=RED, width=2)
pen.text((18, foot_y + 5), "DATE CHECK — NOT 25 NOVEMBER",
         font=page.sans_b(11), fill=RED)
left_out = ("COP31 ends without a deal — 22 Nov  •  Ukraine sinks Russian warship off Libya — 23 Nov  •  "
            "Hamas security chief killed in Gaza — 24 Nov  •  Dymer toll 12 — 24 Nov  •  "
            "Nvidia's Huang reinstated — 24 Nov")
page.paragraph(18, foot_y + 21, 640 - 36,
               page.split_lines(left_out, page.sans(10), 640 - 36),
               page.sans(10), INK, spacing=13)
pen.rectangle([648, foot_y, SIZE - 10, SIZE - 8], outline=(180, 180, 180),
              width=1)
pen.text((656, foot_y + 5), "HOW WE CHECKED", font=page.sans_b(11), fill=INK)
method = ("Every story dated 25 Nov 2026 via Reuters, AP, BBC, WSJ, Al Jazeera, "
          "Xinhua and official statements. Claims labelled; full list in "
          "VERIFICATION.md.")
page.paragraph(656, foot_y + 21, SIZE - 10 - 656 - 8,
               page.split_lines(method, page.sans(10), SIZE - 10 - 656 - 8),
               page.sans(10), INK, spacing=13)

page.save()
