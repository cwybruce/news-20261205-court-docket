#!/usr/bin/env python3
"""Draw the court-docket news image for make.fun news-image-20261205.

A courtroom docket board: the day's world news as numbered docket entries,
all dated 5 DEC 2026. 10 headline cases up top, 31 further cases below.
Output: entry.png, 1024x1024, under 1 MiB.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (246, 241, 229)
PANEL = (255, 253, 246)
INK = (28, 34, 54)
FAINT = (90, 88, 78)
RED = (140, 47, 47)
GOLD = (150, 110, 40)
RULE = (178, 166, 138)
ROWLINE = (214, 205, 182)

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONTB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def f(size, bold=False):
    return ImageFont.truetype(FONTB if bold else FONT, size)


def wrap(draw, text, font, max_w, max_lines=None):
    """Greedy word wrap; returns list of lines (truncated with ellipsis)."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    if max_lines and len(lines) > max_lines:
        lines = lines[:max_lines]
        while lines and draw.textlength(lines[-1] + " ...", font=font) > max_w:
            lines[-1] = lines[-1].rsplit(" ", 1)[0] if " " in lines[-1] else lines[-1][:-1]
        lines[-1] = lines[-1] + " ..."
    return lines


LEADS = [
    ("US JOBS SHOCK: 6,000 LOST IN NOV",
     "Nov payrolls fall 6,000 vs +90,000 expected; jobless 4.0%, lowest since Jan 2025; claims at a 57-year low. Fed hike on 8-9 Dec still expected."),
    ("ARMY'S FIRST EXECUTION IN 65 YEARS",
     "Fort Hood shooter Nidal Hasan faces a firing squad at 1pm CST today; the Supreme Court declines to stop it."),
    ("PUTIN TO SKIP FLORIDA G20",
     "Trump says Putin is unlikely to attend the 14-15 Dec summit; Russia will be led by Foreign Minister Lavrov."),
    ("KIM ENDS FIRST STATE VISIT TO CHINA",
     "Kim Jong Un concludes his 1-3 Dec trip after talks with Xi Jinping, marked by pomp and symbolism."),
    ("ISRAEL STRIKES IN SOUTHERN SYRIA",
     "The Israeli military says it struck armed suspects across the border on Friday."),
    ("STRONGEST EL NINO SINCE 1950",
     "WMO warns the record El Nino will persist into 2027; 49m more people could face acute food insecurity."),
    ("GAZA CAMPS FLOOD IN WINTER RAIN",
     "Heavy rain floods displacement camps and hospital wards in the war-battered Strip."),
    ("HUANG TO FACE HOUSE PANEL ON 10 DEC",
     "Nvidia chief Jensen Huang to appear before the House Intelligence Committee; his nuclear clearance stirs Washington."),
    ("FRANCE BACKS TESLA DRIVING RULE",
     "Paris to support EU authorisation of Tesla's assisted driving; bloc vote due 15 Dec."),
    ("TSMC: $100BN MORE, TOTAL IN DISPUTE",
     "Trump hails a $100bn pledge at the Arizona groundbreaking; he says $365bn total, TSMC says $265bn."),
]

DOCKET = [
    (11, "INDIA - RBI lifts repo rate 50bp to 6.0% to tame inflation."),
    (12, "AI - OpenAI revenue stalls at a $50bn run rate; AI stocks slide worldwide."),
    (13, "BRITAIN - King Charles and tech chiefs unveil 10 AI principles at Buckingham Palace."),
    (14, "USA - Ex-security adviser Bolton sentenced to 6 months over classified notes."),
    (15, "IRAN - Pezeshkian: Tehran ready for dialogue with the US; seeks a peaceful end to the conflict."),
    (16, "RUSSIA - Blast at the Sarov nuclear arms site kills five; officials say no radiation risk."),
    (17, "PAPUA - Unrest death toll rises to 62 after independence anniversary rallies."),
    (18, "JAPAN - US military sets new off-base rules after the Okinawa murder case."),
    (19, "CUBA - Mystery plane drops leaflets over Havana; Diaz-Canel denounces a 'flagrant' airspace violation."),
    (20, "AI SAFETY - FT: Anthropic and OpenAI models vulnerable to state hackers; rated at or below RAND level 3 of 5."),
    (21, "CHINA - Tesla starts FSD-based Assisted Driving rollout; Level 2, 64,000 yuan."),
    (22, "BRITAIN - Russell Brand appeals his rape conviction and 10 1/2-year sentence."),
    (23, "USA - Russian state TV correspondent Akinchenko detained in Arlington; Moscow demands his release."),
    (24, "HONG KONG - Abby Choi's ex-husband and two in-laws convicted of murder; life sentences."),
    (25, "VENEZUELA - Opposition leader Edmundo Gonzalez returns from exile in Spain after two years."),
    (26, "PARAGUAY - Ex-first lady Ocampos charged with money laundering over $350,000 in cash."),
    (27, "GAZA - Israel approves pilot deployment of a foreign stabilisation force; 500 troops within 60 days."),
    (28, "INDIA - Four cheetah cubs born at Kuno on International Cheetah Day; national count now 66."),
    (29, "INDIA - Gagan Narang elected unopposed as Indian Olympic Association president."),
    (30, "BANGLADESH - Ex-PM Hasina vows to return home by 31 Dec 'by any means'."),
    (31, "SYRIA - 'Not a single dollar' of Assad-era debt to Iran or Russia, finance minister tells parliament."),
    (32, "CHINA - Detained US scholar Min Zin moved to criminal detention; prosecution expected."),
    (33, "HONG KONG - Joshua Wong appeals his 10-year national security sentence."),
    (34, "MARKETS - Global equity funds regain inflows: $17.14bn in the week to 2 Dec; Europe $11.65bn."),
    (35, "INDIA - Swara Baby Products' $86m IPO draws bids for only 66% of shares."),
    (36, "INDIA - Regulator finds expired flavouring at a Reliance bottler linked to Muralitharan."),
    (37, "OIL - Brent $93.00, WTI $84.38 after a 2%+ tumble; traders eye Middle East disruption."),
    (38, "CRYPTO - Bitcoin defends $50,000 into the weekend after the jobs shock; Big Tech warns AI could break encryption."),
    (39, "WORLD - World Soil Day observed."),
    (40, "SPORT - F1 season finale: qualifying today in Abu Dhabi; the race is Sunday."),
    (41, "TRADE - US tariffs won't hit hard, for now, traders judge."),
]


def draw_scales(d, cx, top, s, color):
    """Small scales-of-justice glyph drawn with lines."""
    # pillar
    d.line([(cx, top + 4), (cx, top + s - 8)], fill=color, width=3)
    # top beam
    d.line([(cx - s // 2, top + 6), (cx + s // 2, top + 6)], fill=color, width=3)
    # finial + base
    d.ellipse([cx - 3, top, cx + 3, top + 6], fill=color)
    d.line([(cx - 10, top + s - 6), (cx + 10, top + s - 6)], fill=color, width=3)
    for sx in (-1, 1):
        px = cx + sx * s // 2
        # chains
        d.line([(px, top + 6), (px - 8, top + 18)], fill=color, width=2)
        d.line([(px, top + 6), (px + 8, top + 18)], fill=color, width=2)
        # pan (half bowl)
        d.pieslice([px - 11, top + 16, px + 11, top + 34], 0, 180, fill=color)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # outer double border
    d.rectangle([8, 8, W - 9, H - 9], outline=INK, width=3)
    d.rectangle([16, 16, W - 17, H - 17], outline=RULE, width=1)

    # ---- masthead ----
    draw_scales(d, 92, 30, 52, GOLD)
    draw_scales(d, W - 92, 30, 52, GOLD)
    d.text((W // 2, 26), "COURT OF WORLD AFFAIRS  ·  IN SESSION",
           font=f(13, bold=True), fill=FAINT, anchor="ma")
    d.text((W // 2, 44), "THE DAILY DOCKET", font=f(48, bold=True),
           fill=INK, anchor="ma")
    d.text((W // 2, 98),
           "SATURDAY, 5 DECEMBER 2026  —  THE WORLD'S NEWS, HEARD IN ONE SITTING",
           font=f(15, bold=True), fill=RED, anchor="ma")
    d.line([(40, 126), (W - 40, 126)], fill=INK, width=2)
    d.line([(40, 130), (W - 40, 130)], fill=RULE, width=1)

    # ---- headline cases ----
    d.text((40, 140), "HEADLINE CASES — THE MORNING'S BIG MATTERS",
           font=f(14, bold=True), fill=INK)
    d.text((W - 40, 140), "CASES 01-10", font=f(13, bold=True),
           fill=FAINT, anchor="ra")

    col_w, gap = 472, 0
    x0s = [40, 40 + col_w + 0]
    row_h, top = 56, 164
    for i, (head, detail) in enumerate(LEADS):
        col, row = divmod(i, 5)
        x = x0s[col]
        y = top + row * row_h
        # row separator
        if row:
            d.line([(x, y - 4), (x + col_w, y - 4)], fill=ROWLINE, width=1)
        # number badge
        d.rectangle([x, y + 2, x + 30, y + 32], fill=INK)
        d.text((x + 15, y + 17), "%02d" % (i + 1), font=f(13, bold=True),
               fill=(255, 253, 246), anchor="mm")
        # headline
        d.text((x + 38, y + 2), head, font=f(14, bold=True), fill=INK)
        # detail, right of the badge, up to 2 lines
        lines = wrap(d, detail, f(11), col_w - 38, max_lines=2)
        for li, ln in enumerate(lines):
            d.text((x + 38, y + 20 + li * 13), ln, font=f(11), fill=(52, 52, 62))

    # ---- divider ----
    dy = top + 5 * row_h + 2
    d.line([(40, dy), (W - 40, dy)], fill=INK, width=2)
    d.line([(40, dy + 4), (W - 40, dy + 4)], fill=RULE, width=1)

    # ---- full docket ----
    hy = dy + 12
    d.text((40, hy), "THE FULL DOCKET — 31 FURTHER CASES, ALL HEARD 5 DEC 2026",
           font=f(14, bold=True), fill=INK)
    d.text((W - 40, hy), "CASES 11-41", font=f(13, bold=True),
           fill=FAINT, anchor="ra")

    dtop = hy + 28
    drow_h = 30
    for i, (num, text) in enumerate(DOCKET):
        col, row = divmod(i, 16)
        x = x0s[col]
        y = dtop + row * drow_h
        if row:
            d.line([(x, y - 3), (x + col_w, y - 3)], fill=ROWLINE, width=1)
        d.text((x, y), "%02d" % num, font=f(12, bold=True), fill=RED)
        lines = wrap(d, text, f(12), col_w - 32, max_lines=2)
        for li, ln in enumerate(lines):
            d.text((x + 32, y + li * 14), ln, font=f(12), fill=(52, 52, 62))

    # ---- footer ----
    fy = dtop + 16 * drow_h + 4
    d.line([(40, fy), (W - 40, fy)], fill=RULE, width=1)
    d.text((W // 2, fy + 8),
           "ALL 41 CASES DATED 5 DECEMBER 2026  ·  SOURCES: REUTERS & WIRE REPORTS  ·  make.fun news-image-20261205",
           font=f(11), fill=FAINT, anchor="ma")

    img.save(OUT, optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
