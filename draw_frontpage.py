"""Draw the front page for Saturday 28 November 2026.

Flat editorial newspaper front page, 1024x1024, Pillow only.
Run: python3 draw_frontpage.py  -> writes entry.png next to this file.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
NAVY = (20, 33, 61)
GOLD = (201, 162, 39)
RED = (179, 32, 44)
BLUE = (70, 130, 180)
LIGHT_BLUE = (178, 216, 235)
GREY = (120, 120, 115)
DARK = (30, 30, 40)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def fit(path, text, max_w, start):
    size = start
    while size > 10:
        f = font(path, size)
        if f.getlength(text) <= max_w:
            return f
        size -= 1
    return font(path, size)


def wrap(draw, text, f, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=f) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_center(d, y, s, f, fill, x0=0, x1=W):
    w = d.textlength(s, font=f)
    d.text(((x0 + x1 - w) / 2, y), s, font=f, fill=fill)
    return y + f.size + 2


def kicker(d, x, y, s, color=RED):
    f = font(SANS_B, 17)
    d.text((x, y), s, font=f, fill=color)
    return y + 24


def panel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    d.rectangle([x, y, x + w, y + 30], fill=(232, 226, 210))
    d.line([x, y + 30, x + w, y + 30], fill=INK, width=2)


def headline_block(d, x, y, w, text, start=30):
    f = fit(SERIF_B, text, w, start)
    # wrap headline if too long even at min size
    lines = wrap(d, text, f, w)
    yy = y
    for ln in lines:
        d.text((x, yy), ln, font=f, fill=INK)
        yy += f.size + 4
    return yy


def deck_block(d, x, y, w, text, size=19):
    f = font(SANS, size)
    lines = wrap(d, text, f, w)
    yy = y
    for ln in lines:
        d.text((x, yy), ln, font=f, fill=INK)
        yy += size + 5
    return yy


def draw():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 24

    # 1. Masthead
    d.rectangle([0, 0, W, 108], fill=NAVY)
    d.rectangle([0, 108, W, 112], fill=GOLD)
    f = fit(SERIF_B, "THE WORLD IN ONE PAGE", W - 40, 58)
    text_center(d, 14, "THE WORLD IN ONE PAGE", f, (255, 255, 255))
    f2 = font(SANS_B, 26)
    text_center(d, 74, "SATURDAY 28 NOVEMBER 2026", f2, GOLD)

    # 2. Lead story
    lx, ly, lw, lh = mx, 124, W - 2 * mx, 316
    d.rectangle([lx, ly, lx + lw, ly + lh], outline=INK, width=2)
    # sky + skyline illustration strip (top of lead panel)
    ix, iy, iw, ih = lx + 2, ly + 2, lw - 4, 150
    d.rectangle([ix, iy, ix + iw, iy + ih], fill=LIGHT_BLUE)
    # clearing sky: sun + clouds
    d.ellipse([ix + iw - 110, iy + 12, ix + iw - 50, iy + 72], fill=(255, 214, 90))
    for cx, cy in [(ix + 60, iy + 30), (ix + 300, iy + 55), (ix + 620, iy + 25)]:
        d.ellipse([cx, cy, cx + 90, cy + 28], fill=(255, 255, 255))
        d.ellipse([cx + 25, cy - 12, cx + 105, cy + 18], fill=(255, 255, 255))
    # skyline
    import random
    random.seed(7)
    bx = ix + 10
    while bx < ix + iw - 30:
        bw = random.randint(36, 62)
        bh = random.randint(35, 68)
        d.rectangle([bx, iy + ih - bh, bx + bw, iy + ih], fill=NAVY)
        for wy in range(iy + ih - bh + 8, iy + ih - 6, 14):
            for wx in range(bx + 6, bx + bw - 6, 14):
                d.rectangle([wx, wy, wx + 6, wy + 8], fill=GOLD)
        bx += bw + 6
    # balloons
    for cx, cy, col in [(ix + 130, iy + 28, RED), (ix + 430, iy + 18, (30, 90, 160)),
                        (ix + 720, iy + 38, GOLD)]:
        d.ellipse([cx - 42, cy, cx + 42, cy + 56], fill=col, outline=INK, width=2)
        d.line([cx - 18, cy + 56, cx - 10, cy + 78], fill=INK, width=2)
        d.line([cx + 18, cy + 56, cx + 10, cy + 78], fill=INK, width=2)
        d.rectangle([cx - 12, cy + 78, cx + 12, cy + 92], outline=INK, width=2)
    # crowd dots along bottom of illustration (in front of buildings)
    for i in range(60):
        cx = ix + 12 + i * 16
        d.ellipse([cx, iy + ih - 12, cx + 9, iy + ih - 3], fill=GOLD, outline=INK, width=1)
    # lead text
    ty = ly + 162
    ty = kicker(d, lx + 14, ty, "LEAD  •  NEW YORK")
    f = fit(SERIF_B, "MACY'S PARADE MARCHES AT LAST", lw - 28, 40)
    d.text((lx + 14, ty), "MACY'S PARADE MARCHES AT LAST", font=f, fill=INK)
    ty += f.size + 10
    facts = [
        "100th parade, a day late — first postponement ever",
        "400,000+ still without power after Thanksgiving storm",
        "Outages down from 900,000+ as crews restore power",
    ]
    ff = font(SANS, 20)
    for fact in facts:
        d.ellipse([lx + 16, ty + 6, lx + 24, ty + 14], fill=RED)
        d.text((lx + 32, ty), fact, font=ff, fill=INK)
        ty += 28

    # 3. Middle row
    my, mh, mw = 452, 238, (W - 2 * mx - 16) // 2
    # Left: Taiwan
    x = mx
    panel(d, x, my, mw, mh)
    d.text((x + 12, my + 5), "TAIWAN", font=font(SANS_B, 17), fill=RED)
    # illustration: ballot box + warplanes
    ix, iy, iw, ih = x + 2, my + 32, mw - 4, 78
    d.rectangle([ix, iy, ix + iw, iy + ih], fill=(200, 220, 240))
    # warplanes (small triangles, kept clear of the VOTE label)
    for px, py in [(ix + 310, iy + 12), (ix + 390, iy + 28), (ix + 340, iy + 46)]:
        d.polygon([(px, py), (px - 26, py + 10), (px, py + 8)], fill=NAVY)
    # ballot box
    d.rectangle([ix + 30, iy + 28, ix + 130, iy + ih - 6], fill=(255, 255, 255), outline=INK, width=2)
    d.rectangle([ix + 30, iy + 28, ix + 130, iy + 42], fill=RED)
    d.rectangle([ix + 66, iy + 18, ix + 94, iy + 30], fill=(255, 255, 255), outline=INK, width=2)
    d.text((ix + 150, iy + 40), "VOTE", font=font(SANS_B, 24), fill=NAVY)
    ty = my + 118
    ty = headline_block(d, x + 12, ty, mw - 24,
                        "TAIWAN VOTES AS CHINA SENDS WARPLANES", 26)
    deck_block(d, x + 12, ty + 4, mw - 24,
               "Local elections across 22 cities and counties; 33 warplanes, 8 warships around the island", 18)

    # Right: Afghanistan
    x = mx + mw + 16
    panel(d, x, my, mw, mh)
    d.text((x + 12, my + 5), "AFGHANISTAN", font=font(SANS_B, 17), fill=RED)
    ix, iy, iw, ih = x + 2, my + 32, mw - 4, 78
    d.rectangle([ix, iy, ix + iw, iy + ih], fill=(235, 220, 190))
    # school building
    d.rectangle([ix + 30, iy + 22, ix + 200, iy + ih - 6], fill=(255, 255, 255), outline=INK, width=2)
    d.polygon([(ix + 20, iy + 22), (ix + 115, iy + 2), (ix + 210, iy + 22)], fill=RED)
    d.rectangle([ix + 100, iy + 52, ix + 130, iy + ih - 6], fill=NAVY)
    d.text((ix + 215, iy + 30), "SCHOOL", font=font(SANS_B, 22), fill=INK)
    # rescue cross, small and clear of the SCHOOL label
    d.rectangle([ix + 395, iy + 18, ix + 425, iy + 48], fill=RED)
    d.rectangle([ix + 385, iy + 28, ix + 435, iy + 38], fill=RED)
    ty = my + 118
    ty = headline_block(d, x + 12, ty, mw - 24,
                        "BLAST BESIDE SCHOOL KILLS 7 IN KUNAR", 26)
    deck_block(d, x + 12, ty + 4, mw - 24,
               "At least 7 killed, 97 injured in eastern Afghanistan; blast from a mining explosives depot", 18)

    # 4. Bottom row
    by, bh = 700, 200
    # Left: Ukraine (night)
    x = mx
    panel(d, x, by, mw, bh)
    d.text((x + 12, by + 5), "UKRAINE", font=font(SANS_B, 17), fill=RED)
    ix, iy, iw, ih = x + 2, by + 32, mw - 4, 62
    d.rectangle([ix, iy, ix + iw, iy + ih], fill=(16, 24, 48))
    for px, py in [(ix + 40, iy + 14), (ix + 120, iy + 30), (ix + 200, iy + 12),
                   (ix + 300, iy + 28), (ix + 380, iy + 16), (ix + 430, iy + 36)]:
        d.ellipse([px, py, px + 10, py + 10], fill=GOLD)
        d.ellipse([px + 3, py + 3, px + 7, py + 7], fill=RED)
    d.rectangle([ix, iy + ih - 22, ix + iw, iy + ih], fill=(40, 40, 55))
    ty = by + 102
    ty = headline_block(d, x + 12, ty, mw - 24,
                        "RUSSIA CLAIMS 1,246 DRONES DOWNED", 26)
    deck_block(d, x + 12, ty + 4, mw - 24,
               "Record overnight claim, unverified; Kyiv offers Black Sea ceasefire; Zelensky urges US pressure on Putin", 18)

    # Right: Gulf (night desert)
    x = mx + mw + 16
    panel(d, x, by, mw, bh)
    d.text((x + 12, by + 5), "GULF", font=font(SANS_B, 17), fill=RED)
    ix, iy, iw, ih = x + 2, by + 32, mw - 4, 62
    d.rectangle([ix, iy, ix + iw, iy + ih], fill=(16, 24, 48))
    d.ellipse([ix + 340, iy + 8, ix + 390, iy + 58], fill=(255, 214, 90))
    # missile trail arc
    d.line([(ix + 60, iy + 50), (ix + 150, iy + 30), (ix + 240, iy + 18)], fill=GOLD, width=4)
    d.polygon([(ix + 240, iy + 18), (ix + 210, iy + 12), (ix + 215, iy + 28)], fill=RED)
    # explosion star
    ex, ey = ix + 110, iy + 22
    for ang in range(0, 360, 45):
        import math
        r = 16
        d.line([ex, ey, ex + r * math.cos(math.radians(ang)),
                ey + r * math.sin(math.radians(ang))], fill=GOLD, width=3)
    d.rectangle([ix, iy + ih - 22, ix + iw, iy + ih], fill=(120, 90, 50))
    ty = by + 102
    ty = headline_block(d, x + 12, ty, mw - 24,
                        "SAUDI INTERCEPTS MISSILE AIMED AT RIYADH", 26)
    deck_block(d, x + 12, ty + 4, mw - 24,
               "Houthi cruise missile destroyed — third weapon fired at the kingdom in 72 hours", 18)

    # 5. Footer (taller: three lines at 16pt, no clipping)
    d.rectangle([0, 912, W, 986], fill=NAVY)
    d.rectangle([0, 912, W, 916], fill=GOLD)
    ff = font(SANS_B, 16)
    footer = ("ALSO: Victoria conservatives win landslide, ending 12 years of Labor — "
              "Germany passes record €556bn budget — Kenya cult leader guilty over 123 deaths — "
              "Spain votes Sunday in snap election — India 116 for 6 in 2nd Test v New Zealand")
    lines = wrap(d, footer, ff, W - 48)
    yy = 920
    for ln in lines:
        d.text((24, yy), ln, font=ff, fill=(255, 255, 255))
        yy += 20
    sf = font(SANS, 15)
    text_center(d, 992, "Sources: Reuters, AP, Anadolu, The Hindu — as reported by 02:30 UTC, 29 Nov 2026",
                sf, (90, 90, 90))

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print(out, img.size, os.path.getsize(out))


if __name__ == "__main__":
    draw()
