#!/usr/bin/env python3
"""Draw entry.png: a newspaper front page summing up 5 December 2026.

All artwork is drawn with PIL shapes only: no photos, no copied art,
no network. The output is a fixed 1024x1024 PNG, byte-identical on
every run (no timestamps, no randomness).

Stories (each verified against reports dated Saturday 5 December 2026,
or against reports of an event scheduled for that day):
  1. Fort Hood: Nidal Hasan, 56, faces a firing squad at 1 p.m. CST -
     the first U.S. military execution since 1961, and the first by
     firing squad since World War II - for killing 13 soldiers in
     2009. The Supreme Court refused on Friday to halt it
     (Reuters / AP / CNN, 4 Dec, reporting the 5 Dec execution).
  2. SpaceX Falcon 9 flies NROL-132, the 16th batch of National
     Reconnaissance Office spy satellites, from Vandenberg
     11:48 a.m.-2:48 p.m. PT - a day late after Friday's delay
     (SpaceX / Launch Library, 5 Dec).
  3. Australia's heatwave eases on the east coast on Saturday as a
     cool change follows Friday's record 40C+ peak (Sydney cools
     to 28C), while extreme-heat warnings stay in force inland
     into next week (Reuters / weather reports, 4-5 Dec).
  4. Gagan Narang, 43, takes charge as Indian Olympic Association
     president today - the first Olympic medallist to lead it -
     succeeding P. T. Usha for a four-year term to 2030
     (PTI / IANS: results formally declared Saturday 5 Dec).
  5. Also today: a rest day in the Geneva world chess match
     (Sindarov leads Gukesh 5.5-3.5, Game 10 on Sunday);
     Edmundo Gonzalez joins Maria Corina Machado at a Catholic
     pilgrimage in Venezuela; World Soil Day and International
     Volunteer Day are marked worldwide.

Deliberately EXCLUDED as 2-4 Dec news: Bitcoin under $50,000
(Friday 4 Dec); John Bolton sentenced to six months (Fri 4 Dec);
Woolworths breach (Fri 4 Dec); chess Game 9 (Fri 4 Dec); the
Lebanon grenade attack (Thu 3 Dec, confirmed Fri 4 Dec); the
UN Horn of Africa appeal (Wed 2 Dec); the Nobel committee
shake-up (Wed 2 Dec); the Syria debt refusal (Wed 2 Dec);
Joshua Wong's appeal (lodged Thu 3 Dec); the Hormuz sea-drone
strike (Thu 3 Dec); Germany summoning Russia's ambassador
(Thu 3 Dec); the ASIO Bondi warning (Wed 2 Dec).

Layout budget (y): masthead 14-128, date band 134-168,
lead 178-472, row 2 492-688, row 3 708-884, footer 900-1006.
In rows 2-3 each cell splits into text (left, 280 wide) and
art (right, ~164 wide) so text and art never overlap.
"""
import math

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 232)
INK = (20, 20, 20)
RED = (178, 32, 38)
DARKRED = (120, 18, 24)
BLUE = (29, 60, 108)
GOLD = (198, 156, 44)
GREY = (96, 92, 82)
ORANGE = (214, 110, 30)
GREEN = (34, 120, 60)

F = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(F + name, size)


def serif_b(size):
    return font("DejaVuSerif-Bold.ttf", size)


def serif(size):
    return font("DejaVuSerif.ttf", size)


def sans_b(size):
    return font("DejaVuSans-Bold.ttf", size)


def sans(size):
    return font("DejaVuSans.ttf", size)


def fit(draw, text, make, max_size, width):
    """Largest font size (<= max_size) at which text fits width."""
    size = max_size
    while size > 10:
        fnt = make(size)
        if draw.textlength(text, font=fnt) <= width:
            return fnt
        size -= 1
    return make(10)


def wrap(draw, text, fnt, width):
    lines = []
    for para in text.split("\n"):
        words = para.split()
        if not words:
            lines.append("")
            continue
        cur = words[0]
        for w in words[1:]:
            trial = cur + " " + w
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
    return lines


def para(draw, text, fnt, x, y, width, leading, color=INK):
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def rule(draw, x0, y, x1, color=INK, width=2):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


def kicker(draw, text, x, y):
    fnt = sans_b(17)
    draw.text((x, y), text, font=fnt, fill=RED)
    return y + 24


def headline(draw, text, x, y, width, max_size=34, leading=None):
    fnt = fit(draw, text, serif_b, max_size, width)
    leading = leading or (fnt.size + 6)
    return para(draw, text, fnt, x, y, width, leading)


# ---------------------------------------------------------------- art

def art_clock_flag(draw, x, y, w, h):
    """A clock showing 1 o'clock beside a small U.S. flag."""
    cx, cy, r = x + 78, y + h // 2 - 10, 72
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=INK, width=5,
                 fill=(252, 250, 244))
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=GOLD, width=2)
    for i in range(12):
        a = math.radians(i * 30)
        x0 = cx + int((r - 12) * math.sin(a))
        y0 = cy - int((r - 12) * math.cos(a))
        x1 = cx + int((r - 4) * math.sin(a))
        y1 = cy - int((r - 4) * math.cos(a))
        draw.line([(x0, y0), (x1, y1)], fill=INK, width=3)
    a1 = math.radians(30)
    draw.line([(cx, cy),
               (cx + int(40 * math.sin(a1)), cy - int(40 * math.cos(a1)))],
              fill=INK, width=6)
    draw.line([(cx, cy), (cx, cy - 58)], fill=INK, width=4)
    draw.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=RED)
    lab = "1 P.M. TODAY"
    d = draw
    d.text((cx - d.textlength(lab, font=sans_b(16)) / 2, cy + r + 8), lab,
           font=sans_b(16), fill=DARKRED)
    lab2 = "FORT HOOD, TEXAS"
    d.text((cx - d.textlength(lab2, font=sans_b(13)) / 2, cy + r + 30), lab2,
           font=sans_b(13), fill=GREY)
    # flag on a pole
    px = x + 196
    draw.line([(px, y + 12), (px, y + h - 40)], fill=INK, width=5)
    draw.ellipse([px - 5, y + 6, px + 5, y + 16], fill=GOLD)
    fx, fy, fw, fh = px + 5, y + 16, 88, 58
    for i in range(7):
        col = RED if i % 2 == 0 else (252, 250, 244)
        draw.rectangle([fx, fy + i * fh // 7, fx + fw, fy + (i + 1) * fh // 7],
                       fill=col)
    draw.rectangle([fx, fy, fx + 36, fy + fh * 4 // 7], fill=BLUE)
    for r_ in range(3):
        for c_ in range(4):
            draw.ellipse([fx + 5 + c_ * 8, fy + 5 + r_ * 8,
                           fx + 9 + c_ * 8, fy + 9 + r_ * 8],
                          fill=(252, 250, 244))


def art_rocket(draw, x, y, w, h):
    """Falcon 9 climbing past stars, drawn inside (x, y, w, h)."""
    for (sx, sy, sr) in [(x + 8, y + 14, 3), (x + w - 14, y + 26, 2),
                         (x + w - 10, y + 100, 3), (x + 12, y + 120, 2),
                         (x + w - 22, y + 150, 2)]:
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=GOLD)
    bx = x + w // 2 - 15
    draw.polygon([(bx, y + 30), (bx + 15, y + 6), (bx + 30, y + 30)],
                 fill=RED)
    draw.rectangle([bx, y + 30, bx + 30, y + 108], fill=(240, 240, 236),
                   outline=INK, width=2)
    draw.rectangle([bx, y + 54, bx + 30, y + 66], fill=BLUE)
    draw.text((bx - 1, y + 74), "NROL", font=sans_b(11), fill=INK)
    draw.polygon([(bx, y + 92), (bx - 15, y + 122), (bx, y + 108)], fill=RED)
    draw.polygon([(bx + 30, y + 92), (bx + 45, y + 122), (bx + 30, y + 108)],
                 fill=RED)
    draw.polygon([(bx + 4, y + 108), (bx + 26, y + 108), (bx + 15, y + 152)],
                 fill=ORANGE)
    draw.polygon([(bx + 9, y + 108), (bx + 21, y + 108), (bx + 15, y + 136)],
                 fill=GOLD)
    cap = "FALCON 9 · 11:48 A.M. PT"
    draw.text((x + (w - draw.textlength(cap, font=sans_b(13))) / 2, y + h - 22),
              cap, font=sans_b(13), fill=GREY)


def art_heat(draw, x, y, w, h):
    """Blazing sun with a small thermometer, inside (x, y, w, h)."""
    cx, cy, r = x + 52, y + 66, 44
    for i in range(12):
        a = math.radians(i * 30)
        x0 = cx + int((r + 5) * math.cos(a))
        y0 = cy + int((r + 5) * math.sin(a))
        x1 = cx + int((r + 18) * math.cos(a))
        y1 = cy + int((r + 18) * math.sin(a))
        draw.line([(x0, y0), (x1, y1)], fill=ORANGE, width=5)
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD,
                 outline=ORANGE, width=3)
    lab = "28°C"
    draw.text((cx - draw.textlength(lab, font=sans_b(24)) / 2, cy - 16), lab,
              font=sans_b(24), fill=DARKRED)
    tx = x + 116
    draw.rounded_rectangle([tx, y + 16, tx + 28, y + 118], radius=14,
                           outline=INK, width=3, fill=(252, 250, 244))
    draw.ellipse([tx - 10, y + 106, tx + 38, y + 136], fill=RED, outline=INK,
                 width=3)
    draw.rectangle([tx + 8, y + 110, tx + 20, y + 124], fill=RED)
    for i, t in enumerate(["45", "40", "35"]):
        ty = y + 30 + i * 30
        draw.line([(tx + 28, ty), (tx + 38, ty)], fill=INK, width=2)
        draw.text((tx + 40, ty - 8), t, font=sans(12), fill=GREY)
    cap = "EAST COAST · COOL CHANGE"
    draw.text((x + (w - draw.textlength(cap, font=sans_b(13))) / 2, y + h - 22),
              cap, font=sans_b(13), fill=GREY)


def art_rings(draw, x, y, w, h):
    """Five Olympic rings, inside (x, y, w, h)."""
    cols = [BLUE, GOLD, INK, GREEN, RED]
    r = 24
    cx0, cy0 = x + 30, y + 52
    for i, c in enumerate(cols):
        cx = cx0 + (i % 3) * 48
        cy = cy0 + (i // 3) * 30
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=c, width=6)
    cap = "FIRST MEDALLIST TO LEAD THE IOA"
    draw.text((x + (w - draw.textlength(cap, font=sans_b(12))) / 2, y + h - 22),
              cap, font=sans_b(12), fill=GREY)


# ---------------------------------------------------------------- page

def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W - 1, H - 1], outline=INK, width=4)

    # masthead
    title = "THE WORLD IN ONE PAGE"
    tf = fit(d, title, serif_b, 66, 940)
    d.text(((W - d.textlength(title, font=tf)) / 2, 18), title, font=tf,
           fill=INK)
    rule(d, 32, 118, 992, width=3)
    rule(d, 32, 124, 992, width=1)

    # date band
    d.text((32, 136), "SATURDAY, 5 DECEMBER 2026", font=sans_b(24), fill=DARKRED)
    right = "ONE DAY · ONE PAGE · THE WHOLE WORLD"
    d.text((992 - d.textlength(right, font=sans_b(16)), 142), right,
           font=sans_b(16), fill=GREY)
    rule(d, 32, 170, 992, width=2)

    # ---- lead: Fort Hood
    y = 186
    y = kicker(d, "UNITED STATES — JUSTICE", 32, y)
    y = headline(d, "FIRST U.S. MILITARY EXECUTION", 32, y, 640, max_size=40)
    y = headline(d, "IN 65 YEARS DUE AT FORT HOOD TODAY", 32, y, 640,
                 max_size=40)
    y += 6
    deck = ("Nidal Hasan, 56, faces a firing squad at 1 p.m. for the 2009 "
            "killing of 13 soldiers — the first military execution since "
            "1961, and the first by firing squad since World War II. "
            "The Supreme Court refused on Friday to halt it.")
    y = para(d, deck, serif(21), 32, y, 640, 28)
    art_clock_flag(d, 700, 186, 292, 250)
    rule(d, 32, 472, 992, width=2)

    # ---- row 2: SpaceX | heat (text left 280, art right 164)
    y = 492
    y2 = kicker(d, "SPACE — VANDENBERG", 32, y)
    y2 = headline(d, "SPACEX TO FLY SPY SATELLITES TODAY", 32, y2, 280,
                  max_size=23)
    y2 += 4
    para(d, "Falcon 9 carries the NROL-132 batch of reconnaissance "
            "satellites for the U.S. National Reconnaissance Office. "
            "Window 11:48 a.m.–2:48 p.m. PT — a day late after Friday's "
            "delay.", serif(16), 32, y2, 280, 21)
    art_rocket(d, 320, 492, 164, 196)
    d.line([(512, 492), (512, 688)], fill=GREY, width=1)
    y3 = kicker(d, "AUSTRALIA — WEATHER", 528, y)
    y3 = headline(d, "COOL CHANGE EASES EAST COAST HEAT", 528, y3, 280,
                  max_size=23)
    y3 += 4
    para(d, "Sydney cools to 28°C after Friday's record 40°C+ peak, "
            "as a change sweeps the coast — but extreme-heat warnings "
            "stay in force inland into next week.", serif(16), 528, y3,
            280, 21)
    art_heat(d, 816, 492, 176, 196)
    rule(d, 32, 692, 992, width=2)

    # ---- row 3: IOA | also today
    y = 712
    y4 = kicker(d, "INDIA — SPORT", 32, y)
    y4 = headline(d, "OLYMPIC HERO TO LEAD INDIAN OLYMPICS", 32, y4, 280,
                  max_size=23)
    y4 += 4
    para(d, "Shooter Gagan Narang, 43, takes charge as Indian Olympic "
            "Association president today — the first Olympic medallist "
            "to lead it, succeeding P. T. Usha.", serif(16), 32, y4, 280, 21)
    art_rings(d, 320, 712, 164, 172)
    d.line([(512, 712), (512, 884)], fill=GREY, width=1)
    # also today
    d.rectangle([528, 712, 992, 884], outline=INK, width=2)
    d.rectangle([528, 712, 992, 740], fill=INK)
    d.text((544, 717), "ALSO TODAY", font=sans_b(19), fill=PAPER)
    yy = 750
    for head, body in [
        ("CHESS — REST DAY IN GENEVA",
         "Sindarov leads Gukesh 5.5–3.5; Game 10 on Sunday."),
        ("VENEZUELA — PILGRIMAGE",
         "González joins Machado at a pilgrimage today."),
        ("AROUND THE WORLD",
         "World Soil Day and International Volunteer Day."),
    ]:
        d.text((544, yy), head, font=sans_b(15), fill=DARKRED)
        yy += 21
        yy = para(d, body, serif(15), 544, yy, 432, 19)
        yy += 5

    # ---- footer
    rule(d, 32, 900, 992, width=2)
    foot = ("Sources: Reuters · AP · CNN · SpaceX · PTI · The West Australian  —  "
            "every story verified against reports of Saturday 5 December 2026. "
            "Drawn entirely in code — no photographs.")
    para(d, foot, sans(14), 32, 914, 960, 20, color=GREY)
    d.text((32, 972), "THE WORLD IN ONE PAGE — 5 DECEMBER 2026",
           font=sans_b(14), fill=GREY)
    right = "ONE IMAGE · ONE DAY"
    d.text((992 - d.textlength(right, font=sans_b(14)), 972), right,
           font=sans_b(14), fill=GREY)

    return img


if __name__ == "__main__":
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    build().save(out, "PNG")
    print("wrote", out)
