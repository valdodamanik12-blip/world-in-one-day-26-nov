#!/usr/bin/env python3
"""Render entry.png: a newspaper front page for Thursday 26 November 2026."""
from PIL import Image, ImageDraw, ImageFont
import textwrap, os

W = H = 1024
PAPER = (248, 243, 230)
INK = (17, 17, 17)
RED = (165, 28, 28)
NAVY = (24, 48, 84)
GREY = (70, 70, 70)
LIGHT = (238, 230, 210)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def block(draw, x, y, w, kicker, kcolor, headline, hsize, blurb, bsize=19, hcolor=INK):
    draw.text((x, y), kicker, font=font(SANS_B, 15), fill=kcolor)
    y += 22
    hf = font(SERIF_B, hsize)
    for line in wrap(draw, headline, hf, w):
        draw.text((x, y), line, font=hf, fill=hcolor)
        y += int(hsize * 1.12)
    y += 4
    bf = font(SANS, bsize)
    for line in wrap(draw, blurb, bf, w):
        draw.text((x, y), line, font=bf, fill=(35, 35, 35))
        y += int(bsize * 1.28)
    return y

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 36
    # Masthead
    title = "THE WORLD IN ONE DAY"
    tf = font(SERIF_B, 62)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 22), title, font=tf, fill=INK)
    d.line([(M, 98), (W - M, 98)], fill=INK, width=4)
    d.line([(M, 104), (W - M, 104)], fill=INK, width=1)
    # Date bar
    d.rectangle([M, 114, W - M, 150], fill=INK)
    date_text = "Thursday 26 November 2026"
    df = font(SANS_B, 22)
    d.text((M + 14, 121), date_text, font=df, fill=(255, 255, 255))
    right = "GLOBAL EDITION  •  SIX STORIES"
    rf = font(SANS_B, 16)
    d.text((W - M - 14 - d.textlength(right, font=rf), 124), right, font=rf, fill=(255, 220, 120))
    # Lead story
    y = 162
    d.rectangle([M, y, W - M, y + 6], fill=RED)
    block(d, M, y + 16, W - 2 * M,
          "LEAD  •  KUWAIT — GULF", RED,
          "Two Italians killed in drone strike on Kuwait; Iran blamed, Iran denies",
          40,
          "Two Italian technicians for Rheinmetall Italia died when drones hit an air-defence "
          "surveillance station in Kuwait. A Pakistani national and a Kuwaiti army captain were "
          "injured. Italy and Kuwait blame Iran; Tehran denies it, calls the attack suspicious, "
          "warns of a possible false flag and offers a joint investigation. It is the second "
          "reported Iranian attack on Kuwait this month — an attribution still contested.",
          bsize=21)
    ly = 438
    d.line([(M, ly), (W - M, ly)], fill=INK, width=2)
    # Middle grid: 2 columns
    col_w = (W - 2 * M - 24) // 2
    x1, x2 = M, M + col_w + 24
    gy = ly + 14
    block(d, x1, gy, col_w, "SAUDI ARABIA — RED SEA", NAVY,
          "Houthis hit Jizan refinery; one worker killed", 25,
          "A projectile struck Jizan port and refinery, killing a Nepali worker and injuring "
          "several. Saudi forces intercepted a drone near Jeddah and missiles over Riyadh.", bsize=18)
    block(d, x2, gy, col_w, "UKRAINE — EUROPE", NAVY,
          "Russian strikes hit Kyiv and seven regions", 25,
          "Missiles and 113 drones hit overnight: two killed in Kharkiv, seven wounded in Kyiv, "
          "power cut in seven regions. Zelenskyy warns a new large-scale attack is near. Kyiv "
          "reports record Russian losses for November.", bsize=17)
    gy2 = gy + 190
    d.line([(M, gy2 - 8), (W - M, gy2 - 8)], fill=(180, 170, 150), width=1)
    block(d, x1, gy2, col_w, "ASIA — MARKETS", NAVY,
          "Asian markets rebound as chip stocks recover", 25,
          "Taiex rose about 3%, Kospi and Nikkei gained, SoftBank jumped 11%. The Bank of Korea "
          "raised its base rate to 3.25%, a two-year high.", bsize=18)
    block(d, x2, gy2, col_w, "EUROPE — BRUSSELS", NAVY,
          "EU picks Hernandez de Cos to lead the ECB", 25,
          "Eurozone leaders chose Spain's Pablo Hernandez de Cos, now at the BIS, to succeed "
          "Christine Lagarde — the first Spaniard to head the ECB.", bsize=18)
    # Bottom story
    by = gy2 + 190
    d.line([(M, by - 8), (W - M, by - 8)], fill=INK, width=2)
    d.rectangle([M, by, W - M, by + 132], fill=LIGHT)
    block(d, M + 14, by + 10, W - 2 * M - 28, "GAZA — MIDDLE EAST", RED,
          "Israeli strikes kill at least nine in Gaza", 28,
          "A third consecutive night of air attacks despite a year-old ceasefire. A strike in "
          "Deir al-Balah killed Hamas deputy education minister Khaled Abu Nada and his wife; "
          "other strikes killed seven more across Gaza.", bsize=19)
    # Footer
    footer = "Kuwait  •  Saudi Arabia  •  Ukraine  •  Asia markets  •  Europe  •  Gaza  —  one day, worldwide"
    ff = font(SANS_B, 15)
    fw = d.textlength(footer, font=ff)
    d.text(((W - fw) / 2, 990), footer, font=ff, fill=GREY)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, format="PNG", optimize=True)
    print(out)

if __name__ == "__main__":
    main()
