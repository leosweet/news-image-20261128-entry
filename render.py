#!/usr/bin/env python3
"""Draw the 28 November 2026 world-news infographic, 1024x1024 PNG.

Python + PIL only, no network, no AI image generation. Every word is real
rendered text. Output is deterministic: same bytes on every run.
"""
import math

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

NAVY = (20, 33, 61)
GOLD = (201, 162, 39)
PAPER = (247, 243, 234)
CARD = (255, 255, 255)
INK = (24, 24, 24)
LINE = (200, 196, 188)
WHITE = (255, 255, 255)
BODY = (52, 52, 52)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to a pixel width."""
    lines = []
    for para in text.split("\n"):
        line = ""
        for word in para.split(" "):
            trial = (line + " " + word).strip()
            if draw.textlength(trial, font=fnt) <= width:
                line = trial
            else:
                if line:
                    lines.append(line)
                line = word
        if line:
            lines.append(line)
    return lines


def draw_icon(draw, kind, cx, cy, r, color):
    """Small white pictogram inside a coloured disc."""
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)
    w = WHITE
    s = r * 0.62
    if kind == "blast":
        for a in range(8):
            ang = a * math.pi / 4
            x1 = cx + math.cos(ang) * s * 0.35
            y1 = cy + math.sin(ang) * s * 0.35
            x2 = cx + math.cos(ang) * s
            y2 = cy + math.sin(ang) * s
            draw.line([x1, y1, x2, y2], fill=w, width=3)
        draw.ellipse([cx - s * 0.3, cy - s * 0.3, cx + s * 0.3, cy + s * 0.3],
                     fill=w)
    elif kind == "drone":
        draw.ellipse([cx - s * 0.28, cy - s * 0.28, cx + s * 0.28, cy + s * 0.28],
                     fill=w)
        for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
            ex, ey = cx + dx * s, cy + dy * s
            draw.line([cx, cy, ex, ey], fill=w, width=3)
            draw.ellipse([ex - 4, ey - 4, ex + 4, ey + 4], outline=w, width=2)
    elif kind == "ballot":
        draw.rectangle([cx - s * 0.7, cy - s * 0.45, cx + s * 0.7, cy + s * 0.55],
                       outline=w, width=3)
        draw.line([cx - s * 0.45, cy, cx - s * 0.1, cy + s * 0.35,
                   cx + s * 0.55, cy - s * 0.4], fill=w, width=3)
    elif kind == "parliament":
        draw.polygon([(cx - s, cy - s * 0.1), (cx, cy - s * 0.8),
                      (cx + s, cy - s * 0.1)], fill=w)
        for i in (-2, -1, 0, 1, 2):
            x = cx + i * s * 0.38
            draw.line([x, cy - s * 0.05, x, cy + s * 0.55], fill=w, width=3)
        draw.line([cx - s, cy + s * 0.6, cx + s, cy + s * 0.6], fill=w, width=3)
    elif kind == "ship":
        draw.polygon([(cx - s, cy + s * 0.1), (cx + s, cy + s * 0.1),
                      (cx + s * 0.65, cy + s * 0.6),
                      (cx - s * 0.65, cy + s * 0.6)], fill=w)
        draw.line([cx, cy - s * 0.75, cx, cy + s * 0.1], fill=w, width=3)
        draw.polygon([(cx, cy - s * 0.75), (cx + s * 0.55, cy - s * 0.3),
                      (cx, cy - s * 0.3)], fill=w)
    elif kind == "school":
        draw.polygon([(cx - s, cy), (cx, cy - s * 0.75), (cx + s, cy)], fill=w)
        draw.rectangle([cx - s * 0.75, cy, cx + s * 0.75, cy + s * 0.6],
                       outline=w, width=3)
        draw.rectangle([cx - s * 0.14, cy + s * 0.15, cx + s * 0.14,
                        cy + s * 0.6], fill=w)


STORIES = [
    dict(tag="AFGHANISTAN", color=(178, 35, 24), icon="blast",
         head="Blast beside a school kills 10",
         body="At least 10 students killed and 100+ hurt when an explosives "
              "depot beside a middle school in Asadabad, Kunar, blew up. "
              "Officials blame negligence."),
    dict(tag="UKRAINE", color=(29, 78, 137), icon="drone",
         head="Record drone night — and a ceasefire offer",
         body="Russia says it downed 1,246 Ukrainian drones overnight, "
              "400+ bound for Moscow — a claim not verified. Kyiv proposes "
              "a Black Sea ceasefire; Zelenskyy offers a front-line freeze."),
    dict(tag="TAIWAN", color=(14, 124, 123), icon="ballot",
         head="Voters back nuclear power; DPP surges",
         body="A referendum scraps the nuclear-free policy, 7.20m to "
              "4.43m. The DPP wins 9 of 22 mayoralties, its best local "
              "result in a decade; the KMT holds Taipei."),
    dict(tag="AUSTRALIA", color=(183, 121, 31), icon="parliament",
         head="Victoria turns blue after 12 years",
         body="The Liberal–National Coalition wins at least 49 of 88 "
              "seats, ending 12 years of Labor rule. Jess Wilson, 36, "
              "becomes premier; Ben Carroll loses his seat."),
    dict(tag="THE GULF", color=(21, 94, 117), icon="ship",
         head="Missile, mines and a disabled ship",
         body="Saudi Arabia intercepts a Houthi missile aimed at Riyadh. "
              "The US disables the Pacific Archer for breaching its Iran "
              "blockade; Iran's Guard claims two tankers hit mines."),
    dict(tag="MYANMAR", color=(22, 101, 52), icon="school",
         head="School strike kills at least 30, opposition says",
         body="A military airstrike on a school and monastery in Magway, "
              "first reported Saturday, kills at least 30, including an "
              "infant and children. The toll is unverified."),
]

FOOTER = ("ALSO TODAY:  Kenya — cult leader Mackenzie convicted of 123 "
          "manslaughter counts  •  Germany passes a record €556bn budget  "
          "•  14 migrants found dead off the Canary Islands  •  Netanyahu "
          "offers a rotating premiership  •  Spain votes Sunday")
SOURCES = ("Sources: AP, Reuters, BBC, AFP, ABC, Focus Taiwan, Dawn, "
           "The Hindu — all reported 28 November 2026")


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.rectangle([0, 118, W, 122], fill=GOLD)
    f_title = font(SERIF_B, 46)
    f_sub = font(SANS_B, 22)
    title = "SATURDAY 28 NOVEMBER 2026"
    tw = d.textlength(title, font=f_title)
    d.text(((W - tw) / 2, 14), title, font=f_title, fill=WHITE)
    sub = "T H E   W O R L D   I N   O N E   P I C T U R E"
    sw = d.textlength(sub, font=f_sub)
    d.text(((W - sw) / 2, 76), sub, font=f_sub, fill=GOLD)

    # Story cards: 2 columns x 3 rows
    f_tag = font(SANS_B, 17)
    f_head = font(SANS_B, 27)
    f_body = font(SANS, 20)
    margin, gap = 16, 12
    cw = (W - 2 * margin - gap) // 2
    ch = 256
    top0 = 134
    for i, st in enumerate(STORIES):
        col, row = i % 2, i // 2
        x0 = margin + col * (cw + gap)
        y0 = top0 + row * (ch + gap)
        x1, y1 = x0 + cw, y0 + ch
        d.rounded_rectangle([x0, y0, x1, y1], radius=10, fill=CARD,
                            outline=LINE, width=1)
        # coloured tag strip
        d.rounded_rectangle([x0, y0, x1, y0 + 38], radius=10,
                            fill=st["color"])
        d.rectangle([x0, y0 + 28, x1, y0 + 38], fill=st["color"])
        d.text((x0 + 14, y0 + 8), st["tag"], font=f_tag, fill=WHITE)
        draw_icon(d, st["icon"], x1 - 30, y0 + 19, 15, st["color"])
        # headline (max 2 lines) + body (max 4 lines)
        tx = x0 + 14
        twidth = cw - 28
        lines = wrap(d, st["head"], f_head, twidth)[:2]
        y = y0 + 50
        for ln in lines:
            d.text((tx, y), ln, font=f_head, fill=INK)
            y += 34
        blines = wrap(d, st["body"], f_body, twidth)[:4]
        y += 6
        for ln in blines:
            d.text((tx, y), ln, font=f_body, fill=BODY)
            y += 30

    # Footer band
    fy = top0 + 3 * ch + 2 * gap + 12
    d.rectangle([0, fy, W, H], fill=NAVY)
    d.rectangle([0, fy, W, fy + 4], fill=GOLD)
    f_foot = font(SANS, 16)
    f_src = font(SANS, 14)
    flines = wrap(d, FOOTER, f_foot, W - 32)[:2]
    y = fy + 12
    for ln in flines:
        d.text((16, y), ln, font=f_foot, fill=WHITE)
        y += 22
    d.text((16, fy + 62), SOURCES, font=f_src, fill=(190, 196, 210))

    img.save(OUT, "PNG")
    print("wrote", OUT, img.size)


if __name__ == "__main__":
    main()
