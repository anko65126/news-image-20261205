"""Draw the front page for Saturday 5 December 2026 and save entry.png.

A single 1024x1024 newspaper front: masthead, one lead story with a
drawn panel, four short stories in a grid, and a dark ticker band
along the bottom. Everything is drawn with PIL, no network, no
randomness, so repeated runs write identical bytes.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (17, 17, 17)
RED = (163, 22, 33)
GREY = (90, 86, 76)
BAND = (24, 24, 28)
EMBER = (214, 110, 34)
DUSK = (52, 58, 84)
SMOKE = (120, 116, 108)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FONT_DIR + "DejaVuSerif-Bold.ttf"
SERIF = FONT_DIR + "DejaVuSerif.ttf"
SANS = FONT_DIR + "DejaVuSans.ttf"
SANS_B = FONT_DIR + "DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def block(draw, x, y, max_w, lines, fnt, fill=INK, gap=6):
    """Draw wrapped lines starting at (x, y); return the y below them."""
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + gap
    return y


def rule(draw, y, weight=2, color=INK, x0=36, x1=988):
    draw.rectangle([x0, y, x1, y + weight - 1], fill=color)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 36
    right = W - mx

    # Masthead.
    name_f = font(SERIF_B, 84)
    name = "THE DAILY LEDGER"
    nw = d.textlength(name, font=name_f)
    d.text(((W - nw) / 2, 30), name, font=name_f, fill=INK)
    date_f = font(SANS_B, 21)
    dateline = "SATURDAY, 5 DECEMBER 2026  |  ONE DAY, ONE PAGE"
    dw = d.textlength(dateline, font=date_f)
    d.text(((W - dw) / 2, 128), dateline, font=date_f, fill=GREY)
    rule(d, 158, 6)
    rule(d, 168, 2)

    # Lead story.
    kick_f = font(SANS_B, 20)
    d.text((mx, 186), "UKRAINE", font=kick_f, fill=RED)
    head_f = font(SERIF_B, 46)
    headline = "RUSSIAN STRIKES KILL 25 IN KYIV AND DAMAGE GERMAN EMBASSY"
    y = block(d, mx, 214, right - mx,
              wrap(d, headline, head_f, right - mx), head_f, gap=4)
    deck_f = font(SERIF, 21)
    deck = ("Berlin summons Moscow's ambassador as the war nears its fifth "
            "year, and Washington warns NATO allies of unimaginable danger "
            "if the fighting spreads.")
    y = block(d, mx, y + 6, right - mx,
              wrap(d, deck, deck_f, right - mx), deck_f, gap=4)

    # Drawn panel: a city skyline at dusk, smoke rising, one ember glow.
    px0, py0, px1, py1 = mx, 392, right, 566
    d.rectangle([px0, py0, px1, py1], fill=DUSK)
    for sx, sy in [(150, 40), (420, 28), (700, 46)]:
        d.ellipse([px0 + sx, py0 + sy, px0 + sx + 14, py0 + sy + 14],
                  fill=(235, 228, 200))
    towers = [(0, 96, 74, 174), (84, 66, 150, 174), (160, 110, 214, 174),
              (224, 54, 296, 174), (306, 92, 372, 174), (382, 70, 440, 174),
              (450, 116, 520, 174), (530, 60, 606, 174), (616, 100, 682, 174),
              (692, 78, 760, 174), (770, 108, 830, 174), (840, 64, 916, 174),
              (926, 120, 952, 174)]
    for x0, y0, x1, y1 in towers:
        d.rectangle([px0 + x0, py0 + y0, px0 + x1, py0 + y1], fill=INK)
        for wy in range(y0 + 12, y1 - 8, 18):
            for wx in range(x0 + 8, x1 - 8, 16):
                d.rectangle([px0 + wx, py0 + wy, px0 + wx + 5, py0 + wy + 7],
                            fill=(240, 214, 120))
    # Smoke columns curling up from two towers, kept inside the panel.
    for bx, base in [(260, 58), (565, 66)]:
        for i in range(4):
            d.ellipse([px0 + bx + i * 5, py0 + base - i * 12,
                       px0 + bx + 34 + i * 5, py0 + base + 22 - i * 12],
                      fill=SMOKE)
    # Ember glow low over the skyline.
    d.ellipse([px0 + 660, py0 + 118, px0 + 780, py0 + 174], fill=EMBER)
    d.ellipse([px0 + 690, py0 + 132, px0 + 750, py0 + 174], fill=(240, 170, 60))
    cap_f = font(SANS, 15)
    d.text((px0 + 8, py1 - 26),
           "KYIV AFTER THE OVERNIGHT STRIKES.",
           font=cap_f, fill=(255, 255, 255))
    rule(d, 584, 2)

    # Four short stories in a two-by-two grid.
    stories = [
        ("ASIA",
         "KIM RETURNS TO PYONGYANG AFTER CHINA TRIP",
         "The North Korean leader ended his Beijing visit as both sides vowed closer ties."),
        ("INDONESIA",
         "PAPUA SELF-RULE RIOTS KILL 62",
         "Unrest over self-rule left dozens dead; diplomats urged calm as the toll climbed."),
        ("RUSSIA",
         "FIRE AT SAROV NUCLEAR CENTRE KILLS FIVE",
         "Officials said the blaze at the research site posed no radiation risk to the public."),
        ("INDIA",
         "RESERVE BANK LIFTS REPO RATE TO 6%",
         "The central bank raised its policy rate by half a point to fight inflation."),
    ]
    col_w = (right - mx - 28) // 2
    s_head = font(SERIF_B, 24)
    s_deck = font(SERIF, 18)
    row_y = [604, 742]
    for idx, (kick, head, deck_txt) in enumerate(stories):
        cx = mx if idx % 2 == 0 else mx + col_w + 28
        cy = row_y[idx // 2]
        d.text((cx, cy), kick, font=kick_f, fill=RED)
        hy = block(d, cx, cy + 28, col_w,
                   wrap(d, head, s_head, col_w), s_head, gap=2)
        block(d, cx, hy + 2, col_w,
              wrap(d, deck_txt, s_deck, col_w), s_deck, gap=3)
    rule(d, 730, 1, GREY)
    d.line([mx + col_w + 14, 604, mx + col_w + 14, 872], fill=GREY, width=1)

    # Dark ticker band along the bottom.
    d.rectangle([mx, 892, right, 968], fill=BAND)
    tick_f = font(SANS_B, 15)
    tick = ("GAZA RAINS FLOOD CAMPS   |   EL NINO STRONGEST ON RECORD   |   "
            "U.S. JOBS MISS SETS UP FED MEETING")
    tw = d.textlength(tick, font=tick_f)
    d.text(((W - tw) / 2, 918), tick, font=tick_f, fill=(240, 236, 224))
    foot_f = font(SANS, 15)
    foot = "THE DAILY LEDGER  --  SUMMING UP SATURDAY 5 DECEMBER 2026"
    fw = d.textlength(foot, font=foot_f)
    d.text(((W - fw) / 2, 984), foot, font=foot_f, fill=GREY)

    # Thin frame around the whole page to hold the composition together.
    d.rectangle([14, 14, W - 15, H - 15], outline=INK, width=2)

    img.save("entry.png", format="PNG")


if __name__ == "__main__":
    main()
