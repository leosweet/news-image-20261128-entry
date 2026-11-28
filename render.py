# render.py — draws the news-image-20261128 entry: a 1024x1024 editorial
# infographic summing up Saturday 28 November 2026's world news.
# makefun anchor e4914049da9968b624040d3587b00f84fcb7f294 round 34363290
# All stories were first reported on 28 November 2026 (AP, Reuters, BBC,
# The Hindu, ABC, Focus Taiwan, Xinhua). No AI image generation: every
# pixel is drawn with PIL; all text is real rendered text.
# Deterministic: no timestamps, no randomness, fixed font paths.

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.environ.get("RENDER_OUT", "entry.png")

SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_centered(draw, y, text, fnt, fill, x0=0, x1=W):
    w = draw.textlength(text, font=fnt)
    draw.text(((x0 + x1 - w) / 2, y), text, font=fnt, fill=fill)


# ---------------------------------------------------------------- stories
# (tag, accent colour, headline, summary, pictogram kind)
STORIES = [
    (
        "AFGHANISTAN  ·  KUNAR",
        "#C0392B",
        "Blast beside a school kills 7 children",
        "An explosion at a depot storing mining explosives next to a middle "
        "school in Asadabad killed seven students and injured about 97. "
        "Officials blame negligence; the toll may rise.",
        "blast",
    ),
    (
        "UKRAINE  ·  RUSSIA",
        "#1F618D",
        "Record drone night in the air war",
        "Russia says it shot down 1,246 Ukrainian drones overnight, over "
        "400 headed for Moscow \u2014 a claim not independently verified. "
        "Kyiv proposed a Black Sea ceasefire; Moscow has not replied.",
        "drone",
    ),
    (
        "TAIWAN",
        "#117A65",
        "Taiwan votes yes to nuclear power again",
        "Voters backed scrapping the \u201cnuclear-free homeland\u201d policy, "
        "7.43m to 4.56m. In local polls the KMT won 11 of 22 mayoralties, "
        "the DPP 10; Taipei\u2019s Chiang Wan-an was re-elected.",
        "ballot",
    ),
    (
        "AUSTRALIA  ·  VICTORIA",
        "#7D3C98",
        "Conservatives sweep Victoria in a landslide",
        "The Liberal\u2013National Coalition ended 12 years of Labor rule. "
        "Jess Wilson, 36, will be the state\u2019s youngest premier since "
        "federation \u2014 and the first woman to win the job at an election.",
        "parliament",
    ),
    (
        "KENYA",
        "#B7950B",
        "Doomsday cult leader guilty of 123 deaths",
        "A court in Mombasa convicted Paul Mackenzie of the manslaughter "
        "of 123 followers he told to fast to death in the Shakahola forest.",
        "scales",
    ),
    (
        "GERMANY  ·  ECONOMY",
        "#2E4053",
        "Germany passes record \u20ac556bn budget",
        "The Bundestag approved 2027 spending of \u20ac556 billion, with "
        "\u20ac210.4bn in new borrowing \u2014 the second-highest since World "
        "War II \u2014 by 317 votes to 260.",
        "bars",
    ),
]

ALSO = (
    "Also on 28 November: Saudi air defences intercepted a Houthi missile "
    "aimed at Riyadh  ·  Spain votes Sunday in a snap election  ·  "
    "Netanyahu proposed rotating Israel\u2019s premiership"
)
SOURCES = (
    "Sources: AP  ·  Reuters  ·  BBC  ·  The Hindu  ·  ABC  ·  "
    "Focus Taiwan  ·  Xinhua \u2014 all reported 28 November 2026"
)

# ---------------------------------------------------------------- palette
PAPER = "#F7F2E7"
NAVY = "#14213D"
GOLD = "#C9A227"
INK = "#1A1A1A"
GREY = "#5D6D7E"
CARD = "#FFFFFF"
LINE = "#D5D0C2"


def pictogram(draw, kind, cx, cy, r, colour):
    """Small geometric pictogram inside a circle of radius r at (cx, cy)."""
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=colour, width=3)
    s = r * 0.55
    if kind == "blast":
        # starburst
        pts = []
        import math

        for i in range(16):
            ang = math.pi * i / 8
            rr = s if i % 2 == 0 else s * 0.45
            pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
        draw.polygon(pts, fill=colour)
    elif kind == "drone":
        draw.rectangle([cx - s * 0.7, cy - s * 0.3, cx + s * 0.7, cy + s * 0.3],
                       fill=colour)
        for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
            draw.line([cx + dx * s * 0.7, cy + dy * s * 0.55,
                       cx + dx * s * 1.05, cy + dy * s * 0.85],
                      fill=colour, width=3)
            draw.ellipse([cx + dx * s * 1.05 - 5, cy + dy * s * 0.85 - 5,
                          cx + dx * s * 1.05 + 5, cy + dy * s * 0.85 + 5],
                         fill=colour)
    elif kind == "ballot":
        draw.rectangle([cx - s * 0.8, cy - s * 0.2, cx + s * 0.8, cy + s * 0.9],
                       outline=colour, width=3)
        draw.rectangle([cx - s * 0.35, cy - s * 0.2, cx + s * 0.35, cy + s * 0.05],
                       fill=PAPER)
        # check mark above the box
        draw.line([cx - s * 0.7, cy - s * 0.35, cx - s * 0.1, cy + s * 0.25],
                  fill=colour, width=4)
        draw.line([cx - s * 0.1, cy + s * 0.25, cx + s * 0.9, cy - s * 0.85],
                  fill=colour, width=4)
    elif kind == "parliament":
        # roof + columns
        draw.polygon([(cx - s, cy - s * 0.1), (cx, cy - s * 0.9),
                      (cx + s, cy - s * 0.1)], fill=colour)
        for i, dx in enumerate((-0.6, -0.2, 0.2, 0.6)):
            draw.rectangle([cx + dx * s - 4, cy - s * 0.05,
                            cx + dx * s + 4, cy + s * 0.8], fill=colour)
        draw.rectangle([cx - s, cy + s * 0.8, cx + s, cy + s * 0.95], fill=colour)
    elif kind == "scales":
        draw.line([cx, cy - s, cx, cy + s * 0.9], fill=colour, width=3)
        draw.line([cx - s, cy - s * 0.45, cx + s, cy - s * 0.45],
                  fill=colour, width=3)
        for dx in (-1, 1):
            draw.line([cx + dx * s, cy - s * 0.45, cx + dx * s, cy + s * 0.2],
                      fill=colour, width=2)
            draw.polygon([(cx + dx * s - s * 0.35, cy + s * 0.2),
                          (cx + dx * s + s * 0.35, cy + s * 0.2),
                          (cx + dx * s, cy + s * 0.65)], outline=colour, width=2)
        draw.rectangle([cx - s * 0.55, cy + s * 0.9, cx + s * 0.55, cy + s],
                       fill=colour)
    elif kind == "bars":
        heights = (0.5, 0.8, 0.65, 1.0)
        bw = s * 0.42
        for i, h in enumerate(heights):
            x0 = cx - s + i * (s * 0.5)
            draw.rectangle([x0, cy + s - h * s, x0 + bw, cy + s], fill=colour)


def draw_card(draw, x, y, w, h, story):
    tag, colour, headline, summary, kind = story
    draw.rectangle([x, y, x + w, y + h], fill=CARD, outline=LINE, width=1)
    draw.rectangle([x, y, x + w, y + 6], fill=colour)
    pad = 16
    tx = x + pad
    tw = w - 2 * pad
    # tag row with pictogram at right
    tag_f = font(SANS_B, 17)
    draw.text((tx, y + 18), tag, font=tag_f, fill=colour)
    pictogram(draw, kind, x + w - pad - 20, y + 34, 20, colour)
    # headline (up to 2 lines)
    head_f = font(SERIF_B, 25)
    lines = wrap(draw, headline, head_f, tw)
    hy = y + 58
    for ln in lines[:2]:
        draw.text((tx, hy), ln, font=head_f, fill=INK)
        hy += 31
    # summary (up to 4 lines)
    sum_f = font(SANS, 17)
    slines = wrap(draw, summary, sum_f, tw)
    sy = hy + 6
    for ln in slines[:4]:
        draw.text((tx, sy), ln, font=sum_f, fill="#333333")
        sy += 22


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead
    d.rectangle([0, 0, W, 168], fill=NAVY)
    draw_centered(d, 26, "THE WORLD IN ONE PICTURE",
                  font(SANS_B, 28), GOLD)
    # auto-fit the date so it never clips: largest size that fits 968 px
    date_text = "SATURDAY 28 NOVEMBER 2026"
    date_size = 60
    while (d.textlength(date_text, font=font(SERIF_B, date_size)) > 968
           and date_size > 30):
        date_size -= 1
    draw_centered(d, 64, date_text, font(SERIF_B, date_size), "#FFFFFF")
    d.rectangle([28, 152, W - 28, 155], fill=GOLD)

    # ---- deck line
    draw_centered(d, 182,
                  "Six stories that defined the day \u2014 Kabul \u00b7 Kyiv \u00b7 "
                  "Taipei \u00b7 Melbourne \u00b7 Nairobi \u00b7 Berlin",
                  font(SERIF, 21), GREY)

    # ---- story grid: 2 cols x 3 rows
    cw, ch = 480, 228
    gx, gy = 28, 222
    for i, story in enumerate(STORIES):
        cx = gx + (i % 2) * (cw + 16)
        cy = gy + (i // 2) * (ch + 12)
        draw_card(d, cx, cy, cw, ch, story)

    # ---- footer
    fy = 946
    d.rectangle([28, fy - 8, W - 28, fy - 6], fill=LINE)
    also_f = font(SANS, 17)
    for ln in wrap(d, ALSO, also_f, W - 56):
        d.text((28, fy), ln, font=also_f, fill="#333333")
        fy += 22
    d.text((28, fy + 2), SOURCES, font=font(SANS, 15), fill=GREY)

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, img.size)


if __name__ == "__main__":
    main()
