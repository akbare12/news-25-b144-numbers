#!/usr/bin/env python3
"""Render the news-image-20261125 entry: one 1024x1024 page summing up
Wednesday 25 November 2026 in 50 dated stories (13 panels + 37 ALSO).
Drawn entirely in code with Pillow; no photos, no network, no other files.
Layout follows the dense front-page pattern: kicker bar, big serif date
masthead, NUMBERS strip, UTC strip, region bar, 3 heroes, 10 cards,
world map with numbered pins, ALSO list, HOW SURE legend, DATE CHECK box.
Every story is a 25 November 2026 event; every panel and ALSO item carries
a literal certainty letter (C = confirmed, R = reported, CL = claim)."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FD = "/usr/share/fonts/truetype/dejavu"
def fb(sz): return ImageFont.truetype(os.path.join(FD, "DejaVuSans-Bold.ttf"), sz)
def fr(sz): return ImageFont.truetype(os.path.join(FD, "DejaVuSans.ttf"), sz)
def fi(sz): return ImageFont.truetype(os.path.join(FD, "DejaVuSans-Oblique.ttf"), sz) if os.path.exists(os.path.join(FD, "DejaVuSans-Oblique.ttf")) else ImageFont.truetype(os.path.join(FD, "DejaVuSans.ttf"), sz)
def fs(sz): return ImageFont.truetype(os.path.join(FD, "DejaVuSerif-Bold.ttf"), sz)

CREAM = (245, 240, 230); PAPER = (252, 250, 244); INK = (26, 26, 26)
NAVY = (27, 42, 74); RED = (192, 0, 32); GOLD = (201, 162, 39)
MUT = (107, 107, 107); LINE = (180, 172, 155); GREEN = (27, 120, 70)
TEAL = (14, 110, 110); ORANGE = (196, 90, 10); PURPLE = (96, 60, 140)

def wrap(d, text, font, maxw):
    """Greedy word wrap; returns list of lines that all fit maxw."""
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else:
            if cur: lines.append(cur)
            cur = wd
    if cur: lines.append(cur)
    return lines

def fit_lines(d, text, font, maxw, maxlines):
    """Wrap, shrinking the bold font until the text fits in maxlines lines."""
    sz = font.size
    while sz > 9:
        ls = wrap(d, text, font, maxw)
        if len(ls) <= maxlines: return ls, font
        sz -= 1; font = fb(sz)
    return wrap(d, text, font, maxw)[:maxlines], font

def draw_badge(d, x, y, num, cert, r=13):
    """Numbered circle (top-left of a scene) + certainty chip (top-right)."""
    d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=NAVY, outline=(255, 255, 255), width=2)
    t = str(num); f = fb(13)
    d.text((x + r - d.textlength(t, font=f) / 2, y + r - 7), t, font=f, fill=(255, 255, 255))
    chip = {"C": GREEN, "R": NAVY, "CL": RED}[cert]
    f2 = fb(11); wch = d.textlength(cert, font=f2) + 10
    return chip, f2, wch

def scene_base(d, x, y, w, h, sky, ground=None):
    d.rectangle([x, y, x + w, y + h], fill=sky)
    if ground: d.rectangle([x, y + h - 14, x + w, y + h], fill=ground)

# ---------------- DATA: 13 panels ----------------
# (num, kicker, headline, deck, source, cert, region, scene-badge, scene fn key)
HEROES = [
 (1, "WASHINGTON · TRADE", "TRUMP HITS 14 PARTNERS WITH NEW TARIFFS",
  "WHY IT MATTERS: China faces 20%, the highest rate, and it could rise to 40% if the trade truce fails. EU 15%, Vietnam 20%, India 17%.",
  "USTR · Reuters", "C", "GLOBAL", "20%", "tariff"),
 (2, "SEOUL · MARKETS", "KOSPI CRASHES 6.2% IN AI CHIP SELLOFF",
  "WHY IT MATTERS: The AI rally is cracking — Samsung -9.87%, SK Hynix -11.05% as spending doubts spread. Kospi falls 308.52 to 4,697.51.",
  "Korea Exchange · Reuters", "C", "EAST ASIA", "-6.2%", "chart"),
 (3, "JIUQUAN · SPACE", "FIRST FOREIGN ASTRONAUT BOARDS TIANGONG",
  "WHY IT MATTERS: First foreign astronaut on Tiangong — Pakistan's Zeeshan Ali, 40, joins the crew. Shenzhou-24 docks in about 3.5 hours.",
  "Xinhua · Reuters", "C", "EAST ASIA", "08:18", "rocket"),
]
CARDS = [
 (4, "GAZA CITY · CONFLICT", "COL. MOHAMMAD ABUELOUF, 47 — WIFE + 2 CHILDREN DIE IN SHATI",
  "Hamas security chief killed with wife Noura, 41, and daughters 15 and 13 in Shati strike.",
  "C", "MIDDLE EAST", "47", "gaza"),
 (5, "CAIRO · DISASTER", "FUEL TANKER FIRE KILLS 31 IN CAIRO",
  "Tanker overturns on Ring Road in Warraq, Giza; 21 hurt as flames spread to 27 vehicles.",
  "R", "AFRICA", "31", "fire"),
 (6, "CARTAGENA · RESCUE", "76 HOSTAGES FREED IN CARTAGENA SUPERMARKET",
  "Troops storm Exito store after 17-18 hours; 1 captor killed, 4 suspects arrested.",
  "C", "LATIN AMERICA", "76", "store"),
 (7, "CANBERRA · SECURITY", "AUSTRALIA SIGNS $740M SOLOMONS SECURITY PACT",
  "Canberra becomes defence partner of choice; no foreign military base in Solomons.",
  "C", "OCEANIA", "$740M", "islands"),
 (8, "IOWA · BLAST", "ARMY BLOWS UP 5 TONS OF TOXIC EXPLOSIVE",
  "9,500 lbs of lead azide detonated in Middletown; EPA finds no lead in the air.",
  "C", "NORTH AMERICA", "9,500", "blast"),
 (9, "MADRID · EXILE", "ABREGO GARCIA LANDS IN MADRID A FREE MAN",
  "Salvadoran arrives on tourist visa for up to 90 days: 'I am leaving with my freedom.'",
  "C", "EUROPE", "90 DAYS", "plane"),
 (10, "NEW YORK · WEATHER", "MACY'S PARADE DELAYED FIRST TIME IN 100 YEARS",
  "Nor'easter winds force 100th parade to Saturday; balloons grounded above 23 mph.",
  "C", "NORTH AMERICA", "100TH", "balloon"),
 (11, "WASHINGTON · ECONOMY", "US ECONOMY GROWS 4.3% AS CONFIDENCE JUMPS",
  "Q3 GDP revised sharply up; core inflation 3.3%; confidence at two-year high.",
  "R", "NORTH AMERICA", "+4.3%", "growth"),
 (12, "BOGOR · DISASTER", "9 DEAD, 17 TRAPPED IN BOGOR GOLD MINE FLOOD",
  "Miners caught in 100-m shaft at Pongkor, Mt Butak, as river floods the illegal pit.",
  "R", "SOUTHEAST ASIA", "9 DEAD", "mine"),
 (13, "TRIPOLI · LIBYA", "LIBYA VOWS REVENGE AFTER 2 NAVAL OFFICERS DIE",
  "LNA pledges retaliation after 2 officers die in a drone strike on a Russian warship.",
  "R", "AFRICA", "2 LOST", "ship"),
]

# ---------------- DATA: ALSO stories 14-50 (one line each) ----------------
# (num, city, headline, source, cert, region)
ALSO = [
 (14, "Seoul", "Sidecar breaker trips at 09:08", "Korea Exchange", "C", "EAST ASIA"),
 (15, "Seoul", "Foreigners sell 1.95tn won net", "Reuters", "C", "EAST ASIA"),
 (16, "Seoul", "Samsung 170,700; Hynix 1,030,000", "Reuters", "C", "EAST ASIA"),
 (17, "Taipei", "Taiex falls 4.8%; Nikkei down 2.8%", "Reuters", "C", "EAST ASIA"),
 (18, "London", "Brent +3.5% to about $94.81", "Reuters", "R", "GLOBAL"),
 (19, "New York", "S&P 500 closes down 0.25%", "Reuters", "C", "NORTH AMERICA"),
 (20, "Brussels", "EU tariff capped at 15%", "USTR", "C", "EUROPE"),
 (21, "Hanoi", "Vietnam 20%, or 35% if talks fail", "USTR", "C", "EAST ASIA"),
 (22, "New Delhi", "India 17%, or 25% if talks fail", "USTR", "C", "SOUTH ASIA"),
 (23, "Jakarta", "Indonesia at 18% with 4 neighbours", "USTR", "C", "SOUTHEAST ASIA"),
 (24, "Singapore", "Singapore tariff set at 10%", "USTR", "C", "SOUTHEAST ASIA"),
 (25, "Mexico City", "Mexico excluded for now", "USTR", "C", "NORTH AMERICA"),
 (26, "Brasilia", "10% tariff on Embraer aircraft", "USTR", "C", "LATIN AMERICA"),
 (27, "Brasilia", "Higher duties on out-of-quota sugar", "USTR", "C", "LATIN AMERICA"),
 (28, "Washington", "Greer announces after probe", "Reuters", "C", "NORTH AMERICA"),
 (29, "Beijing", "Docks 11:56; crew enters 06:35 GMT", "Xinhua", "C", "EAST ASIA"),
 (30, "Beijing", "Ali back on Shenzhou-23 in 5-10 days", "Xinhua", "C", "EAST ASIA"),
 (31, "Beijing", "18th crewed flight; Tang on 3rd visit", "Xinhua", "C", "EAST ASIA"),
 (32, "Islamabad", "Ali, 40, first Pakistani in orbit", "Reuters", "R", "SOUTH ASIA"),
 (33, "Canberra", "Solomons picks Australia", "pm.gov.au", "C", "OCEANIA"),
 (34, "Canberra", "$670m grants + $70m loans", "DFAT", "C", "OCEANIA"),
 (35, "Honiara", "No foreign base under treaty", "Reuters", "C", "OCEANIA"),
 (36, "Honiara", "Wale silent on China pact fate", "Reuters", "R", "OCEANIA"),
 (37, "Middletown", "68 barrels of lead azide destroyed", "AP", "C", "NORTH AMERICA"),
 (38, "Middletown", "EPA: no lead; FEMA all-clear", "AP", "C", "NORTH AMERICA"),
 (39, "Middletown", "Army calls blast a 'HUGE success'", "AP", "C", "NORTH AMERICA"),
 (40, "Madrid", "Abrego Garcia raises fist", "Reuters", "C", "EUROPE"),
 (41, "Madrid", "Tourist visa, max 90 days", "Reuters", "C", "EUROPE"),
 (42, "Madrid", "'I am leaving with my freedom'", "CNN", "C", "EUROPE"),
 (43, "Madrid", "Lawyer says stay is temporary", "Reuters", "R", "EUROPE"),
 (44, "New York", "Winds 30-40 mph, gusts 50-65", "NWS", "C", "NORTH AMERICA"),
 (45, "New York", "Balloons grounded above 23 mph", "NWS", "C", "NORTH AMERICA"),
 (46, "New York", "Mamdani announces delay", "AP", "C", "NORTH AMERICA"),
 (47, "Cairo", "Fire spreads to 27 vehicles", "AP", "R", "AFRICA"),
 (48, "Cairo", "Cause disputed: driver or cable", "Al-Ahram", "R", "AFRICA"),
 (49, "Gaza City", "Second strike in Karama kills 1", "Reuters", "R", "MIDDLE EAST"),
 (50, "Gaza City", "IDF: Abuelouf planned violations", "IDF", "R", "MIDDLE EAST"),
]

REGION_COLORS = {"NORTH AMERICA": (27, 42, 74), "EAST ASIA": (192, 0, 32),
 "EUROPE": (14, 110, 110), "OCEANIA": (27, 120, 70), "AFRICA": (196, 90, 10),
 "MIDDLE EAST": (96, 60, 140), "LATIN AMERICA": (178, 120, 0),
 "SOUTHEAST ASIA": (0, 110, 160), "SOUTH ASIA": (150, 40, 90), "GLOBAL": (90, 90, 90)}

NUMBERS = [("20%", "CHINA TARIFF · HIGHEST OF 14 PARTNERS"),
 ("-6.16%", "KOSPI FALL · WORST DAY IN ASIA"),
 ("76", "HOSTAGES FREED · CARTAGENA"),
 ("31", "KILLED · CAIRO TANKER FIRE"),
 ("9,500 lbs", "LEAD AZIDE BLOWN UP · IOWA"),
 ("$740m", "AUSTRALIA AID · SOLOMONS / 10 YRS")]
UTC = [("00:18", "lifts off"), ("03:56", "docks"), ("06:30", "hostages freed"),
 ("06:35", "crew enters"), ("15:00", "Iowa blast"), ("17:00", "Cairo fire")]
PINS = {1: (-77, 39), 2: (127, 37.5), 3: (116, 40), 4: (34.5, 31.5),
 5: (31.2, 30), 6: (-75.5, 10.4), 7: (160, -9.4), 8: (-91.2, 40.8),
 9: (-3.7, 40.4), 10: (-74, 40.7), 11: (-87.6, 41.9), 12: (106.8, -6.6),
 13: (13.2, 32.9)}

# ---------------- mini scenes (flat vector, drawn in the strip above the text) ----
def draw_scene(d, key, x, y, w, h, badge):
    scene_base(d, x, y, w, h, (214, 228, 238), (200, 190, 170))
    cx, cy = x + w // 2, y + h // 2
    if h < 40:
        # compact scene for the 30px card strips: one flat accent shape only
        if key == "tariff":
            scene_base(d, x, y, w, h, (27, 42, 74), (150, 60, 40))
            for i, c in enumerate([(192, 0, 32), (201, 162, 39), (14, 110, 110), (27, 120, 70)]):
                d.rectangle([x + 8 + i * 16, y + h - 16, x + 22 + i * 16, y + h - 6], fill=c)
        elif key == "chart":
            scene_base(d, x, y, w, h, (240, 230, 210), (190, 180, 160))
            d.line([(x + 6, y + 6), (x + w // 3, y + 10), (x + 2 * w // 3, y + 16), (x + w - 8, y + h - 8)], fill=(192, 0, 32), width=3)
        elif key == "rocket":
            scene_base(d, x, y, w, h, (16, 24, 48), (60, 50, 40))
            d.polygon([(cx, y + 2), (cx - 6, y + 16), (cx + 6, y + 16)], fill=(255, 255, 255))
            d.rectangle([cx - 6, y + 15, cx + 6, y + 24], fill=(201, 162, 39))
        elif key == "gaza":
            scene_base(d, x, y, w, h, (220, 200, 170), (150, 130, 110))
            d.rectangle([x + 14, y + 8, x + 32, y + h - 6], fill=(120, 100, 80))
            d.rectangle([x + 38, y + 12, x + 54, y + h - 6], fill=(90, 80, 70))
        elif key == "fire":
            scene_base(d, x, y, w, h, (60, 30, 20), (40, 40, 40))
            d.polygon([(cx - 9, y + h - 8), (cx, y + 2), (cx + 9, y + h - 8)], fill=(255, 170, 0))
        elif key == "store":
            scene_base(d, x, y, w, h, (200, 220, 230), (160, 150, 140))
            d.rectangle([x + 10, y + 6, x + w - 10, y + h - 8], fill=(27, 120, 70))
            d.rectangle([x + 16, y + 10, x + w - 16, y + 15], fill=(255, 255, 255))
        elif key == "islands":
            scene_base(d, x, y, w, h, (140, 190, 210), (30, 120, 160))
            d.ellipse([x + 10, y + h - 12, x + 32, y + h - 5], fill=(27, 120, 70))
            d.ellipse([x + w - 38, y + h - 11, x + w - 12, y + h - 5], fill=(27, 120, 70))
        elif key == "blast":
            scene_base(d, x, y, w, h, (230, 220, 190), (180, 160, 130))
            for dx, dy in [(-12, 0), (12, 0), (0, -8), (0, 8), (-8, -6), (8, 6)]:
                d.line([(cx, cy), (cx + dx, cy + dy)], fill=(255, 140, 0), width=3)
            d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(192, 0, 32))
        elif key == "plane":
            scene_base(d, x, y, w, h, (180, 205, 230), (200, 190, 170))
            d.polygon([(x + 10, cy), (x + w - 30, cy - 6), (x + w - 10, cy), (x + w - 30, cy + 6)], fill=(255, 255, 255))
        elif key == "balloon":
            scene_base(d, x, y, w, h, (200, 220, 240), (190, 180, 160))
            d.ellipse([cx - 9, y + 1, cx + 9, y + 17], fill=(192, 0, 32))
            d.line([(cx, y + 17), (cx, y + h - 5)], fill=(90, 90, 90), width=2)
        elif key == "growth":
            scene_base(d, x, y, w, h, (235, 240, 225), (190, 180, 160))
            d.rectangle([x + 10, y + h - 12, x + 22, y + h - 6], fill=(27, 120, 70))
            d.rectangle([x + 28, y + h - 16, x + 40, y + h - 6], fill=(27, 120, 70))
            d.rectangle([x + 46, y + h - 20, x + 58, y + h - 6], fill=(27, 120, 70))
        elif key == "mine":
            scene_base(d, x, y, w, h, (150, 120, 90), (80, 65, 50))
            d.rectangle([cx - 10, y + 3, cx + 10, y + h - 6], fill=(40, 30, 20))
            d.line([(x + 8, y + h - 8), (x + w - 8, y + h - 12)], fill=(30, 120, 160), width=3)
        elif key == "ship":
            scene_base(d, x, y, w, h, (170, 200, 220), (30, 120, 160))
            d.polygon([(x + 12, y + h - 10), (x + w - 12, y + h - 10), (x + w - 20, y + h - 5), (x + 20, y + h - 5)], fill=(120, 60, 40))
            d.rectangle([cx - 2, y + 4, cx + 2, y + h - 10], fill=(255, 255, 255))
        f = fb(13 if len(badge) <= 5 else 11)
        tw = d.textlength(badge, font=f)
        d.rectangle([x + w - tw - 12 - 24, y + h - 18, x + w - 2 - 24, y + h - 2], fill=(20, 20, 20))
        d.text((x + w - tw - 7 - 24, y + h - 17), badge, font=f, fill=(255, 255, 255))
        return
    if key == "tariff":
        scene_base(d, x, y, w, h, (27, 42, 74), (150, 60, 40))
        for i, c in enumerate([(192, 0, 32), (201, 162, 39), (14, 110, 110), (27, 120, 70)]):
            d.rectangle([x + 8 + i * 16, y + h - 34, x + 22 + i * 16, y + h - 16], fill=c)
        d.text((x + w - 52, y + 6), "%", font=fb(26), fill=(255, 255, 255))
    elif key == "chart":
        scene_base(d, x, y, w, h, (240, 230, 210), (190, 180, 160))
        pts = [(x + 6, y + 12), (x + w // 3, y + 18), (x + 2 * w // 3, y + 30), (x + w - 8, y + h - 18)]
        d.line(pts, fill=(192, 0, 32), width=4)
        for px, py in pts: d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(192, 0, 32))
        d.rectangle([x + 8, y + h - 26, x + 20, y + h - 14], fill=(27, 42, 74))
    elif key == "rocket":
        scene_base(d, x, y, w, h, (16, 24, 48), (60, 50, 40))
        for sx, sy in [(x + 20, y + 14), (x + w - 30, y + 10), (x + w // 2, y + 6)]:
            d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
        d.polygon([(cx, y + 6), (cx - 7, y + 30), (cx + 7, y + 30)], fill=(255, 255, 255))
        d.rectangle([cx - 7, y + 28, cx + 7, y + 44], fill=(201, 162, 39))
        d.polygon([(cx - 3, y + 44), (cx + 3, y + 44), (cx, y + 56)], fill=(255, 140, 0))
        d.ellipse([cx + 16, y + 40, cx + 30, y + 54], fill=(120, 160, 200))
    elif key == "gaza":
        scene_base(d, x, y, w, h, (220, 200, 170), (150, 130, 110))
        d.rectangle([x + 14, y + 12, x + 34, y + h - 14], fill=(120, 100, 80))
        d.rectangle([x + 40, y + 18, x + 58, y + h - 14], fill=(90, 80, 70))
        d.ellipse([x + 46, y + 2, x + 66, y + 18], fill=(150, 150, 150))
    elif key == "fire":
        scene_base(d, x, y, w, h, (60, 30, 20), (40, 40, 40))
        d.rectangle([x + 12, y + h - 24, x + w - 12, y + h - 14], fill=(200, 120, 30))
        d.polygon([(cx - 10, y + h - 24), (cx, y + 6), (cx + 10, y + h - 24)], fill=(255, 170, 0))
        d.polygon([(cx - 5, y + h - 24), (cx, y + 16), (cx + 5, y + h - 24)], fill=(255, 220, 60))
    elif key == "store":
        scene_base(d, x, y, w, h, (200, 220, 230), (160, 150, 140))
        d.rectangle([x + 10, y + 10, x + w - 10, y + h - 16], fill=(27, 120, 70))
        d.rectangle([x + 16, y + 16, x + w - 16, y + 24], fill=(255, 255, 255))
        d.ellipse([cx - 5, y + h - 14, cx + 5, y + h - 4], fill=(255, 220, 60))
    elif key == "islands":
        scene_base(d, x, y, w, h, (140, 190, 210), (30, 120, 160))
        d.ellipse([x + 10, y + h - 22, x + 34, y + h - 12], fill=(27, 120, 70))
        d.ellipse([x + w - 40, y + h - 20, x + w - 12, y + h - 10], fill=(27, 120, 70))
        d.polygon([(cx, y + 8), (cx - 8, y + 24), (cx + 8, y + 24)], fill=(201, 162, 39))
    elif key == "blast":
        scene_base(d, x, y, w, h, (230, 220, 190), (180, 160, 130))
        for ang in range(0, 360, 45):
            import math as _m
            ex = cx + int(16 * _m.cos(_m.radians(ang))); ey = cy + int(14 * _m.sin(_m.radians(ang)))
            d.line([(cx, cy), (ex, ey)], fill=(255, 140, 0), width=4)
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(192, 0, 32))
    elif key == "plane":
        scene_base(d, x, y, w, h, (180, 205, 230), (200, 190, 170))
        d.polygon([(x + 10, cy), (x + w - 30, cy - 8), (x + w - 10, cy), (x + w - 30, cy + 8)], fill=(255, 255, 255))
        d.rectangle([x + w - 34, cy - 14, x + w - 28, cy + 14], fill=(27, 42, 74))
    elif key == "balloon":
        scene_base(d, x, y, w, h, (200, 220, 240), (190, 180, 160))
        d.ellipse([cx - 12, y + 2, cx + 12, y + 26], fill=(192, 0, 32))
        d.line([(cx, y + 26), (cx, y + h - 12)], fill=(90, 90, 90), width=2)
        d.rectangle([cx - 8, y + h - 12, cx + 8, y + h - 6], fill=(27, 120, 70))
    elif key == "growth":
        scene_base(d, x, y, w, h, (235, 240, 225), (190, 180, 160))
        d.rectangle([x + 10, y + h - 20, x + 22, y + h - 14], fill=(27, 120, 70))
        d.rectangle([x + 28, y + h - 26, x + 40, y + h - 14], fill=(27, 120, 70))
        d.rectangle([x + 46, y + h - 32, x + 58, y + h - 14], fill=(27, 120, 70))
        d.line([(x + 8, y + h - 22), (x + w - 10, y + 8)], fill=(192, 0, 32), width=3)
    elif key == "mine":
        scene_base(d, x, y, w, h, (150, 120, 90), (80, 65, 50))
        d.rectangle([cx - 12, y + 6, cx + 12, y + h - 14], fill=(40, 30, 20))
        d.line([(x + 8, y + h - 16), (x + w - 8, y + h - 22)], fill=(30, 120, 160), width=4)
        d.ellipse([x + 10, y + 8, x + 20, y + 18], fill=(255, 220, 60))
    elif key == "ship":
        scene_base(d, x, y, w, h, (170, 200, 220), (30, 120, 160))
        d.polygon([(x + 12, y + h - 18), (x + w - 12, y + h - 18), (x + w - 20, y + h - 10), (x + 20, y + h - 10)], fill=(120, 60, 40))
        d.rectangle([cx - 6, y + 8, cx + 14, y + h - 18], fill=(90, 90, 90))
        d.rectangle([cx - 2, y + 8, cx + 2, y + h - 18], fill=(255, 255, 255))
    f = fb(15 if len(badge) <= 5 else 12)
    tw = d.textlength(badge, font=f)
    d.rectangle([x + w - tw - 12, y + h - 20, x + w - 2, y + h - 2], fill=(0, 0, 0, 180) if False else (20, 20, 20))
    d.text((x + w - tw - 7, y + h - 19), badge, font=f, fill=(255, 255, 255))

# ---------------- render ----------------
def render():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    # kicker bar
    d.rectangle([0, 0, W, 22], fill=NAVY)
    d.text((10, 5), "THE WORLD IN ONE DAY", font=fb(11), fill=(255, 255, 255))
    rt = "50 STORIES · 10 REGIONS · EVERY ONE DATED WEDNESDAY 25 NOVEMBER 2026"
    d.text((W - 10 - d.textlength(rt, font=fb(11)), 5), rt, font=fb(11), fill=(255, 255, 255))
    # masthead
    d.text((10, 26), "Wednesday 25 November 2026", font=fs(54), fill=INK)
    d.line([(10, 90), (W - 10, 90)], fill=LINE, width=1)
    sub = "Trump tariffs hit 14 partners  ·  Kospi falls 6.2%  ·  First foreign astronaut boards Tiangong"
    d.text((10, 94), sub, font=fi(15), fill=RED)
    # NUMBERS strip
    cw = (W - 20) // 6
    for i, (num, lab) in enumerate(NUMBERS):
        x0 = 10 + i * cw
        d.text((x0 + 4, 116), num, font=fb(29), fill=RED)
        for j, ln in enumerate(wrap(d, lab, fr(10), cw - 10)):
            d.text((x0 + 4, 148 + j * 12), ln, font=fr(10), fill=INK)
        if i: d.line([(x0, 118), (x0, 168)], fill=LINE, width=1)
    # UTC strip
    d.rectangle([10, 172, W - 10, 190], fill=NAVY)
    d.text((16, 176), "WEDNESDAY IN UTC", font=fb(10), fill=GOLD)
    ux = 150
    for tm, ev in UTC:
        d.text((ux, 176), tm, font=fb(10), fill=GOLD)
        d.text((ux + 38, 176), ev, font=fr(10), fill=(255, 255, 255))
        ux += 38 + int(d.textlength(ev, font=fr(10))) + 16
    # region bar (counts computed from data, must total 50)
    allreg = [p[6] for p in HEROES] + [c[5] for c in CARDS] + [a[5] for a in ALSO]
    counts = {}
    for r in allreg: counts[r] = counts.get(r, 0) + 1
    assert sum(counts.values()) == 50, sum(counts.values())
    order = sorted(counts, key=lambda r: -counts[r])
    x0, yb = 10, 196
    for r in order:
        wseg = int(counts[r] / 50 * (W - 20))
        d.rectangle([x0, yb, x0 + wseg - 1, yb + 13], fill=REGION_COLORS[r])
        lab = r.replace("NORTH AMERICA", "N. AMERICA").replace("LATIN AMERICA", "LATIN AM.").replace("MIDDLE EAST", "M. EAST").replace("SOUTH ASIA", "S. ASIA")
        lt = "%s %d" % (lab, counts[r])
        f9 = fr(9)
        d.text((x0 + max(0, (wseg - d.textlength(lt, font=f9)) / 2), yb + 15), lt, font=f9, fill=INK)
        x0 += wseg
    # heroes: scene on top, headline BELOW the scene with a clean gap
    hw, gap = 328, 12
    for i, (num, kick, head, deck, src, cert, reg, badge, key) in enumerate(HEROES):
        x0 = 10 + i * (hw + gap); y0 = 222
        d.rectangle([x0, y0, x0 + hw, y0 + 186], fill=PAPER, outline=LINE, width=1)
        draw_scene(d, key, x0 + 1, y0 + 1, hw - 2, 62, badge)
        chip, f2, wch = draw_badge(d, x0 + 6, y0 + 6, num, cert)
        d.rectangle([x0 + hw - wch - 6, y0 + 8, x0 + hw - 6, y0 + 26], fill=chip)
        d.text((x0 + hw - wch - 1, y0 + 10), cert, font=f2, fill=(255, 255, 255))
        d.text((x0 + 8, y0 + 68), kick, font=fb(11), fill=RED)
        lines, hfont = fit_lines(d, head, fb(24), hw - 16, 2)
        yy = y0 + 84
        for ln in lines:
            d.text((x0 + 8, yy), ln, font=hfont, fill=INK); yy += hfont.size + 2
        dlines = wrap(d, deck, fr(11), hw - 16)[:3]
        yy = y0 + 134
        for ln in dlines:
            d.text((x0 + 8, yy), ln, font=fr(11), fill=INK); yy += 13
        d.text((x0 + 8, y0 + 176), src, font=fr(10), fill=MUT)
    # cards: 5 + 5, scene strip on top, text strictly below it
    cw2, ch2 = 192, 134
    for idx, (num, kick, head, deck, cert, reg, badge, key) in enumerate(CARDS):
        row, col = idx // 5, idx % 5
        x0 = 10 + col * (cw2 + 8); y0 = 414 + row * (ch2 + 6)
        d.rectangle([x0, y0, x0 + cw2, y0 + ch2], fill=PAPER, outline=LINE, width=1)
        draw_scene(d, key, x0 + 1, y0 + 1, cw2 - 2, 30, badge)
        chip, f2, wch = draw_badge(d, x0 + 5, y0 + 4, num, cert, r=11)
        d.rectangle([x0 + cw2 - wch - 5, y0 + 6, x0 + cw2 - 5, y0 + 22], fill=chip)
        d.text((x0 + cw2 - wch, y0 + 8), cert, font=f2, fill=(255, 255, 255))
        d.text((x0 + 7, y0 + 34), kick, font=fb(10), fill=RED)
        hlines, hf = fit_lines(d, head, fb(15), cw2 - 14, 3)
        yy = y0 + 47
        for ln in hlines:
            d.text((x0 + 7, yy), ln, font=hf, fill=INK); yy += 15
        dlines = wrap(d, deck, fr(11), cw2 - 14)[:3]
        yy = y0 + 47 + len(hlines) * 15 + 2
        for ln in dlines:
            d.text((x0 + 7, yy), ln, font=fr(11), fill=INK); yy += 11
    # section header
    d.text((10, 694), "WHERE IT HAPPENED — PINS 1–13", font=fb(12), fill=NAVY)
    d.text((345, 694), "ALSO ON WEDNESDAY — STORIES 14–50", font=fb(12), fill=NAVY)
    d.line([(10, 710), (W - 10, 710)], fill=LINE, width=1)
    # world map (equirectangular, lon -170..190, lat 75..-55)
    mx0, my0, mw, mh = 10, 716, 325, 126
    def proj(lon, lat):
        return (mx0 + (lon + 170) / 360 * mw, my0 + (75 - lat) / 130 * mh)
    d.rectangle([mx0, my0, mx0 + mw, my0 + mh], fill=(226, 232, 238), outline=LINE, width=1)
    conts = [[(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-75, 73), (-55, 60), (-70, 45), (-80, 32), (-90, 20), (-105, 20), (-115, 30), (-125, 40), (-150, 60)],
     [(-80, 10), (-60, 10), (-40, -5), (-35, -10), (-50, -30), (-70, -55), (-75, -35), (-80, -15)],
     [(-10, 36), (0, 44), (-5, 50), (5, 58), (15, 60), (25, 70), (35, 68), (40, 55), (30, 45), (20, 40), (10, 38)],
     [(-17, 15), (-10, 30), (10, 37), (30, 32), (35, 28), (43, 12), (51, 10), (40, -5), (35, -20), (20, -35), (12, -18), (8, 4), (-8, 5)],
     [(40, 70), (60, 72), (90, 75), (120, 73), (150, 70), (170, 66), (160, 60), (140, 45), (130, 35), (120, 25), (105, 10), (100, 8), (90, 20), (80, 8), (70, 22), (60, 25), (50, 28), (43, 12)],
     [(113, -22), (130, -12), (142, -11), (150, -22), (153, -32), (140, -38), (129, -32), (114, -30)]]
    for poly in conts:
        d.polygon([proj(lo, la) for lo, la in poly], fill=(150, 165, 180))
    for n, (lo, la) in PINS.items():
        px, py = proj(lo, la)
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=(255, 255, 255), width=1)
        t = str(n); f = fb(9)
        d.text((px - d.textlength(t, font=f) / 2, py - 5), t, font=f, fill=(255, 255, 255))
    # HOW SURE legend under the map
    ly = 850
    d.rectangle([10, ly, 335, 948], outline=LINE, width=1, fill=PAPER)
    d.text((18, ly + 6), "HOW SURE", font=fb(11), fill=RED)
    leg = [("C", "CONFIRMED — on the record", GREEN), ("R", "REPORTED — wires / outlets", NAVY),
           ("CL", "CLAIM — one side's account, unverified", RED)]
    yy = ly + 24
    for c, txt, col in leg:
        d.rectangle([18, yy, 38, yy + 14], fill=col)
        d.text((23, yy + 1), c, font=fb(9), fill=(255, 255, 255))
        d.text((44, yy + 1), txt, font=fr(10), fill=INK); yy += 18
    d.text((18, yy + 4), "Pictures drawn in code, not photos.", font=fi(10), fill=MUT)
    d.text((18, yy + 20), "Compiled after Wednesday ended in UTC.", font=fi(10), fill=MUT)
    # ALSO list: two columns, every item carries its literal C/R/CL letter
    fA = fr(10); fAb = fb(10)
    for j, (num, city, head, src, cert, reg) in enumerate(ALSO):
        col = 0 if j < 19 else 1
        row = j if j < 19 else j - 19
        x0 = 345 + col * 336; yy = 716 + row * 12
        if yy > 940: break
        d.text((x0, yy), str(num), font=fAb, fill=REGION_COLORS[reg])
        nx = x0 + 20
        d.text((nx, yy), "[%s]" % cert, font=fAb, fill={"C": GREEN, "R": NAVY, "CL": RED}[cert])
        tx = nx + 24 if cert != "CL" else nx + 30
        line = "%s: %s (%s)" % (city, head, src)
        if d.textlength(line, font=fA) > 336 - (tx - x0) - 4:
            line = line[:52] + "…"
        d.text((tx, yy), line, font=fA, fill=INK)
    # DATE CHECK box
    d.rectangle([10, 954, W - 10, 1014], outline=RED, width=2, fill=PAPER)
    d.rectangle([10, 954, 128, 1014], fill=RED)
    d.text((20, 968), "DATE", font=fb(15), fill=(255, 255, 255))
    d.text((20, 986), "CHECK", font=fb(15), fill=(255, 255, 255))
    dc1 = "LEFT OUT — HAPPENED OTHER DAYS: Huawei verdict 24 Nov · PIF Tower strike 24 Nov · Sudan strikes 24 Nov"
    dc2 = "Nvidia CEO reinstated 23 Nov · Hormuz mine claims 23-24 Nov — none of these is shown as 25 November news."
    d.text((138, 964), dc1, font=fr(11), fill=INK)
    d.text((138, 984), dc2, font=fr(11), fill=INK)
    d.text((10, 1017), "Sources: Reuters · AP · BBC · CNN · Xinhua · Korea Exchange · pm.gov.au — All 50 stories dated Wednesday 25 November 2026.",
           font=fr(9), fill=MUT)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, img.size, os.path.getsize(out), "bytes")

if __name__ == "__main__":
    render()
