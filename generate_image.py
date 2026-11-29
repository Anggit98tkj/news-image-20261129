#!/usr/bin/env python3
"""Draw the 29 November 2026 world-news front page as entry.png (1024x1024).

Layout: a newspaper front page. Masthead "THE WORLD TODAY" with the date,
a lead story on Spain's snap general election with a ballot-box drawing,
then seven brief panels covering the day's other stories, and a source line.
All paths resolve relative to this script's directory, never the cwd.
"""
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
PAPER = (250, 244, 230)
INK = (20, 20, 20)
RED = (178, 34, 34)
BLUE = (24, 62, 120)
GOLD = (201, 162, 39)
LIGHT = (238, 231, 214)
GREY = (90, 90, 90)


def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    for path in (f"/usr/share/fonts/truetype/dejavu/{name}", f"/usr/share/fonts/{name}"):
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default()


def wrap(draw, text, fnt, width):
    out = []
    for para in text.split("\n"):
        out.extend(textwrap.wrap(para, width=width) or [""])
    lines = []
    for line in out:
        while draw.textlength(line, font=fnt) > width:
            cut = line.rfind(" ", 0, int(len(line) * width / max(draw.textlength(line, font=fnt), 1)))
            if cut <= 0:
                cut = len(line) // 2
            lines.append(line[:cut])
            line = line[cut:].lstrip()
        lines.append(line)
    return lines


def text_block(draw, x, y, text, fnt, color, width, leading=None):
    leading = leading or int(fnt.size * 1.25)
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def panel(draw, x, y, w, h, fill=(255, 255, 255)):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=fill, outline=INK, width=2)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 18], fill=RED)
    d.rectangle([0, H - 18, W, H], fill=RED)

    # Masthead
    d.text((512, 66), "THE WORLD TODAY", font=font(64, True), fill=INK, anchor="mm")
    d.text((512, 118), "SATURDAY 29 NOVEMBER 2026", font=font(30, True), fill=RED, anchor="mm")
    d.line([(36, 148), (988, 148)], fill=INK, width=4)
    d.line([(36, 156), (988, 156)], fill=INK, width=2)

    # Lead story: Spain election
    panel(d, 36, 172, 952, 300)
    # Ballot box drawing on the left
    d.rectangle([70, 250, 270, 400], fill=BLUE, outline=INK, width=3)
    d.rectangle([70, 250, 270, 288], fill=GOLD, outline=INK, width=3)
    d.rectangle([150, 212, 190, 252], fill=(255, 255, 255), outline=INK, width=3)
    d.text((170, 330), "VOTA", font=font(40, True), fill=(255, 255, 255), anchor="mm")
    d.text((170, 378), "29 NOV", font=font(22, True), fill=(255, 255, 255), anchor="mm")
    d.text((300, 196), "SPAIN VOTES IN SNAP ELECTION", font=font(34, True), fill=INK)
    text_block(d, 300, 240, "Spaniards vote on Sunday in a snap general election. The People's Party leads the polls but looks short of a majority, so it would likely need support from Vox to govern.", font(24), INK, 660)
    d.text((300, 430), "Lead story  •  Madrid", font=font(20, True), fill=RED)

    # Brief panels: two columns x four rows (last cell is the sources note)
    briefs = [
        ("HORMUZ", "Two tankers hit naval mines in the Strait of Hormuz, a key oil shipping lane."),
        ("GULF", "Pakistan sends troops to Saudi Arabia after Houthi attacks on the kingdom."),
        ("MYANMAR", "Airstrikes hit a wedding in Moe Bye and a market in Mrauk-U; at least 30 killed."),
        ("AFGHANISTAN", "Blast near a school in Kunar kills 10, mostly children. Reported Sunday; the blast was on 28 Nov."),
        ("TAIWAN", "Local elections: the KMT holds Taipei while the DPP wins 10 of 22 cities and counties."),
        ("THE HAGUE", "Duterte's ICC trial opens on Monday 30 November."),
        ("BRITAIN", "US forces repelled a drone incursion at RAF Lakenheath in England."),
    ]
    x0, y0 = 36, 492
    cw, ch, gx, gy = 468, 112, 16, 12
    for i, (tag, body) in enumerate(briefs):
        x = x0 + (i % 2) * (cw + gx)
        y = y0 + (i // 2) * (ch + gy)
        panel(d, x, y, cw, ch)
        d.text((x + 16, y + 12), tag, font=font(20, True), fill=RED)
        text_block(d, x + 16, y + 42, body, font(19), INK, cw - 32, leading=24)

    # Sources cell
    sx = x0 + (7 % 2) * (cw + gx)
    sy = y0 + (7 // 2) * (ch + gy)
    panel(d, sx, sy, cw, ch, fill=LIGHT)
    d.text((sx + 16, sy + 12), "SOURCES", font=font(20, True), fill=BLUE)
    text_block(d, sx + 16, sy + 42, "Reuters, AP, CNN, AFP, FT, SCMP, Focus Taiwan, ICC.", font(19), INK, cw - 32, leading=24)

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG")
    print(f"wrote {out} {W}x{H}")


if __name__ == "__main__":
    main()
