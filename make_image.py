"""Render entry.png: the world's news of Thursday 26 November 2026 in one image.

Build-time only (needs Pillow + Windows fonts). main.py just copies the committed PNG.
Sources: Anadolu Agency "Morning Briefing: Nov. 26, 2026"; Euronews bulletin 26 Nov 2026.
"""
import math
import random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W = H = 1024
F = "C:/Windows/Fonts/"
rng = random.Random(26112026)
INK = (24, 20, 16)
PAPER = (240, 231, 211)


def font(name, size):
    return ImageFont.truetype(F + name, size)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def center(d, text, f, cx, y, fill, **kw):
    w = d.textlength(text, font=f)
    d.text((cx - w / 2, y), text, font=f, fill=fill, **kw)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------------- masthead ----------------
center(d, "THE DAILY WORLD", font("georgiab.ttf", 50), W / 2, 6, INK)
d.line([(24, 66), (W - 24, 66)], fill=INK, width=3)
d.line([(24, 70), (W - 24, 70)], fill=INK, width=1)
sm = font("georgia.ttf", 15)
d.text((26, 74), "VOL. CLXXV", font=sm, fill=INK)
center(d, "THURSDAY, 26 NOVEMBER 2026", font("georgiab.ttf", 16), W / 2, 74, INK)
w = d.textlength("ALL TIME ZONES", font=sm)
d.text((W - 26 - w, 74), "ALL TIME ZONES", font=sm, fill=INK)
d.line([(24, 96), (W - 24, 96)], fill=INK, width=2)

# ---------------- hero scene ----------------
X0, Y0, X1, Y1 = 24, 104, W - 24, 690
hw, hh = X1 - X0, Y1 - Y0
hero = Image.new("RGB", (hw, hh))
hd = ImageDraw.Draw(hero)
for y in range(hh):
    t = y / hh
    c = lerp((10, 14, 38), (196, 84, 34), t ** 1.7)
    hd.line([(0, y), (hw, y)], fill=c)
# stars
for _ in range(90):
    x, y = rng.randrange(hw), rng.randrange(int(hh * 0.5))
    hd.point((x, y), fill=(230, 230, 255))
# moon
hd.ellipse([690, 40, 740, 90], fill=(240, 236, 210))
hd.ellipse([702, 36, 752, 86], fill=lerp((10, 14, 38), (196, 84, 34), 0.05))

# skyline of Riyadh: tall towers silhouette
base = hh - 170
sil = (14, 10, 18)
rng2 = random.Random(5)
x = 0
while x < hw:
    bw = rng2.randrange(26, 54)
    bh = rng2.randrange(40, 150)
    hd.rectangle([x, base - bh, x + bw, base], fill=sil)
    for wy in range(base - bh + 8, base - 6, 14):
        for wx in range(x + 5, x + bw - 6, 10):
            if rng2.random() < 0.28:
                hd.rectangle([wx, wy, wx + 3, wy + 5], fill=(255, 200, 90))
    x += bw + rng2.randrange(0, 6)
# Kingdom-Centre-style tower with the sky-bridge opening
tx = 330
hd.polygon([(tx - 34, base), (tx - 22, base - 270), (tx - 6, base - 300), (tx, base - 300),
            (tx + 16, base - 300), (tx + 32, base - 270), (tx + 44, base)], fill=(10, 8, 14))
hd.polygon([(tx - 6, base - 300), (tx + 6, base - 250), (tx + 16, base - 300)], fill=lerp((10, 14, 38), (196, 84, 34), 0.3))
# a second landmark: Faisaliyah-style globe tower
gx = 640
hd.polygon([(gx - 16, base), (gx - 6, base - 200), (gx + 6, base - 200), (gx + 16, base)], fill=(10, 8, 14))
hd.ellipse([gx - 22, base - 250, gx + 22, base - 206], fill=(10, 8, 14))
hd.line([(gx, base - 250), (gx, base - 290)], fill=(10, 8, 14), width=3)
# ground
hd.rectangle([0, base, hw, hh], fill=(12, 9, 14))
hd.rectangle([0, base, hw, base + 4], fill=(120, 60, 28))

# glow layer: flares, interceptions
glow = Image.new("RGB", (hw, hh), (0, 0, 0))
gd = ImageDraw.Draw(glow)


def missile_trail(x0, y0, x1, y1, col, width):
    n = 60
    for i in range(n):
        t = i / n
        xx = x0 + (x1 - x0) * t
        yy = y0 + (y1 - y0) * t + 18 * math.sin(t * 3)
        r = 1 + t * width
        a = lerp((0, 0, 0), col, t ** 1.2)
        gd.ellipse([xx - r, yy - r, xx + r, yy + r], fill=a)


# incoming Houthi ballistic missiles from the left/top
missile_trail(-10, 40, 318, 170, (255, 170, 70), 5)
missile_trail(-10, 120, 255, 215, (255, 150, 60), 4)
missile_trail(110, -10, 480, 150, (255, 190, 90), 4)
# interceptors rising and bursts
bursts = [(330, 175, 62), (470, 150, 46), (258, 214, 34)]
for bx, by, br in bursts:
    for k in range(br, 0, -2):
        c = lerp((255, 245, 220), (230, 90, 20), k / br)
        gd.ellipse([bx - k, by - k, bx + k, by + k], fill=tuple(int(v * (1 - k / br * 0.4)) for v in c))
for ix, iy in [(250, 410), (380, 425), (560, 415)]:
    gd.line([(ix, iy), (ix + 60, iy - 330)], fill=(120, 150, 255), width=2)
    gd.line([(ix, iy), (ix + 60, iy - 330)], fill=(120, 150, 255), width=2)
# drones: small bright dots with tails over the Eastern Province (right)
for dx, dy in [(760, 120), (850, 170)]:
    gd.line([(dx + 80, dy - 30), (dx, dy)], fill=(255, 120, 60), width=2)
    gd.polygon([(dx - 8, dy), (dx + 6, dy - 4), (dx + 6, dy + 4)], fill=(255, 220, 160))
glow_b = glow.filter(ImageFilter.GaussianBlur(7))
from PIL import ImageChops
hero = ImageChops.add(hero, glow_b)
hero = ImageChops.add(hero, glow.filter(ImageFilter.GaussianBlur(1)))
hd = ImageDraw.Draw(hero)

# crisp interceptor trails + drone shapes on top
for ix, iy in [(250, 410), (380, 425), (560, 415)]:
    hd.line([(ix, iy), (ix + 60, iy - 330)], fill=(200, 215, 255), width=1)
for dx, dy in [(760, 120), (850, 170)]:
    hd.polygon([(dx - 10, dy), (dx + 8, dy - 5), (dx + 8, dy + 5)], fill=(255, 235, 190))

# bottom gradient for headline legibility
shade = Image.new("L", (hw, hh), 0)
sdw = ImageDraw.Draw(shade)
for y in range(hh):
    t = max(0, (y - hh * 0.55) / (hh * 0.45))
    sdw.line([(0, y), (hw, y)], fill=int(215 * t ** 1.1))
hero = Image.composite(Image.new("RGB", (hw, hh), (6, 4, 8)), hero, shade)
hd = ImageDraw.Draw(hero)

# place tags
tag = font("arialbd.ttf", 15)


def place_tag(x, y, text, ax=None, ay=None):
    tw = hd.textlength(text, font=tag)
    hd.rectangle([x, y, x + tw + 16, y + 26], fill=(250, 240, 215), outline=INK)
    hd.text((x + 8, y + 4), text, font=tag, fill=INK)
    if ax is not None:
        hd.line([(x + 8, y + 26), (ax, ay)], fill=(250, 240, 215), width=2)
        hd.ellipse([ax - 4, ay - 4, ax + 4, ay + 4], fill=(250, 240, 215))


place_tag(12, 14, "HOUTHI LAUNCH · YEMEN")
place_tag(300, 230 - 70, "RIYADH · 2 MISSILES INTERCEPTED", 306, base - 300 + 20)
place_tag(hw - 340, 14, "EASTERN PROVINCE · 2 DRONES DOWNED")
place_tag(470, 300, "JEDDAH PORT · JAZAN PORT HIT", 560, base - 20)

# kicker + headline
kick = font("arialbd.ttf", 19)
hd.rectangle([14, hh - 205, 206, hh - 179], fill=(200, 30, 24))
hd.text((22, hh - 202), "GULF WAR · LIVE", font=kick, fill=(255, 245, 230))
hf = font("impact.ttf", 74)
hd.text((14, hh - 176), "MISSILES RAIN", font=hf, fill=(255, 245, 225), stroke_width=2, stroke_fill=(8, 4, 8))
hd.text((14, hh - 98), "ON RIYADH", font=hf, fill=(255, 190, 70), stroke_width=2, stroke_fill=(8, 4, 8))
img.paste(hero, (X0, Y0))
d = ImageDraw.Draw(img)
d.rectangle([X0, Y0, X1, Y1], outline=INK, width=3)

# deck line right under the hero
d.text((26, 696), "Saudi air defences down Houthi ballistic missiles as Trump and NATO's Rutte talk Iran and Ukraine.",
       font=font("georgia.ttf", 15), fill=INK)
d.line([(24, 720), (W - 24, 720)], fill=INK, width=2)

# ---------------- briefs band ----------------
briefs = [
    ("MAR-A-LAGO", "Trump hosts NATO chief Rutte;\nUkraine war, Iran, defence spend.", "pact"),
    ("UKRAINE", "Russian missile and drone barrage\nkills at least 3; Duma passes budget.", "drone"),
    ("TARIFFS", "US readies new levies on China,\nEU and 12 partners from January.", "tag"),
    ("HUAWEI", "US jury convicts Huawei and three\nunits of fraud; Beijing protests.", "chip"),
    ("US STORM", "New Jersey declares emergency;\nMacy's parade pushed to Saturday.", "storm"),
    ("BRUSSELS", "EU leaders clash over record budget\namid Ukraine funding standoff.", "euro"),
]
cw = (W - 48) // 3
ch = 188
bt = font("georgiab.ttf", 17)
bb = font("georgia.ttf", 14)


def icon(kind, cx, cy):
    c = INK
    if kind == "pact":
        d.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], outline=c, width=3)
        d.line([(cx - 14, cy), (cx + 14, cy)], fill=c, width=2)
        d.line([(cx, cy - 14), (cx, cy + 14)], fill=c, width=2)
    elif kind == "drone":
        d.polygon([(cx - 15, cy + 8), (cx + 15, cy - 2), (cx - 3, cy - 10)], fill=c)
        d.line([(cx - 15, cy + 8), (cx - 22, cy + 14)], fill=c, width=2)
    elif kind == "tag":
        d.polygon([(cx - 14, cy - 8), (cx + 4, cy - 14), (cx + 16, cy), (cx + 2, cy + 14), (cx - 14, cy + 8)], outline=c, width=3)
        d.ellipse([cx - 8, cy - 4, cx - 2, cy + 2], fill=c)
    elif kind == "chip":
        d.rectangle([cx - 10, cy - 10, cx + 10, cy + 10], outline=c, width=3)
        for k in (-6, 0, 6):
            d.line([(cx + k, cy - 16), (cx + k, cy - 10)], fill=c, width=2)
            d.line([(cx + k, cy + 10), (cx + k, cy + 16)], fill=c, width=2)
    elif kind == "storm":
        d.ellipse([cx - 16, cy - 12, cx + 6, cy + 4], fill=c)
        d.ellipse([cx - 4, cy - 16, cx + 16, cy + 2], fill=c)
        d.polygon([(cx + 2, cy + 2), (cx - 6, cy + 12), (cx, cy + 12), (cx - 4, cy + 20), (cx + 8, cy + 8), (cx + 2, cy + 8)], fill=(200, 30, 24))
    elif kind == "euro":
        for k in range(12):
            a = k * math.pi / 6
            d.ellipse([cx + 13 * math.cos(a) - 2, cy + 13 * math.sin(a) - 2, cx + 13 * math.cos(a) + 2, cy + 13 * math.sin(a) + 2], fill=c)


for i, (head, body, ic) in enumerate(briefs):
    col, row = i % 3, i // 3
    x = 24 + col * cw
    y = 730 + row * 132
    if col:
        d.line([(x - 6, y), (x - 6, y + 120)], fill=INK, width=1)
    icon(ic, x + 28, y + 28)
    d.text((x + 58, y + 6), head, font=bt, fill=(150, 20, 16))
    d.line([(x + 58, y + 30), (x + cw - 18, y + 30)], fill=INK, width=1)
    d.multiline_text((x + 58, y + 36), body.replace("\n", "\n"), font=bb, fill=INK, spacing=4)
    if row == 0:
        d.line([(24, y + 122), (W - 24, y + 122)], fill=INK, width=1)

# footer
d.line([(24, H - 30), (W - 24, H - 30)], fill=INK, width=2)
center(d, "Compiled from Anadolu Agency and Euronews reports of 26 Nov 2026 · illustration is original, not a photograph",
       font("georgia.ttf", 12), W / 2, H - 24, INK)

img.save("entry.png", optimize=True)
print("saved", img.size)
