#!/usr/bin/env python3
"""Ember-grid broadsheet: Thursday 3 December 2026, 41 stories, 1024x1024."""
from PIL import Image, ImageDraw, ImageFont
import textwrap, math

W = H = 1024
CREAM = (247, 239, 224); PAPER = (253, 250, 242); INK = (24, 20, 18)
NAVY = (20, 33, 61); EMBER = (196, 65, 12); EMBER2 = (232, 106, 44)
GOLD = (214, 154, 44); TEAL = (23, 107, 110); GREY = (96, 88, 78)
RED = (168, 24, 24); SKY = (186, 214, 226); SAND = (238, 214, 170)

FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size): return ImageFont.truetype(FD + name, size)
SERIF_B = "DejaVuSerif-Bold.ttf"; SERIF = "DejaVuSerif.ttf"
SANS = "DejaVuSans.ttf"; SANS_B = "DejaVuSans-Bold.ttf"

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

def wrap(s, font, width):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width: cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def para(x, y, s, font, width, fill=INK, lh=None, maxlines=9):
    lh = lh or int(font.size * 1.18)
    for ln in wrap(s, font, width)[:maxlines]:
        text(x, y, ln, font, fill); y += lh
    return y

# ---------- masthead: thin navy ribbon, giant black serif date on cream ----------
d.rectangle([0, 0, W, 27], fill=NAVY)
text(12, 5, "THE EMBER LEDGER", F(SANS_B, 15), (255, 255, 255))
text(W - 12, 5, "41 STORIES  ·  ONE PAGE  ·  WORLD EDITION", F(SANS_B, 14), GOLD, "ra")
text(W // 2, 32, "THURSDAY 3 DECEMBER 2026", F(SERIF_B, 57), INK, "ma")
text(W // 2, 98, "The world in one page — verified, dated, and checked twice", F(SERIF, 16), GREY, "ma")
# ember ticker band
d.rectangle([0, 122, W, 150], fill=EMBER)
tick = "KYIV MALL HIT ◆ NEPAL TOLL 5,366 ◆ BITCOIN -14% ◆ GAZA TENTS FLOODED ◆ CLIPPER 20:14 UTC ◆ EL NIÑO RECORD"
text(W // 2, 129, tick, F(SANS_B, 13), (255, 255, 255), "ma")

# ---------- KPI strip ----------
kpis = [("5,366", "NEPAL FLOOD DEAD"), ("20,000+", "GAZA TENTS FLOODED"),
        ("-14%", "BITCOIN IN ONE DAY"), ("850", "INDIA SEATS VOTED"),
        ("$84.72", "OIL AFTER HORMUZ CLAIM"), ("3,200 km", "CLIPPER OVER ATLANTIC")]
kw = W // 6
for i, (num, lab) in enumerate(kpis):
    x = i * kw
    if i: d.line([x, 158, x, 202], fill=EMBER2, width=2)
    text(x + kw // 2, 156, num, F(SERIF_B, 27), EMBER, "ma")
    text(x + kw // 2, 190, lab, F(SANS_B, 9), NAVY, "ma")
d.line([0, 208, W, 208], fill=INK, width=2)
text(12, 212, "02:21 UTC  Mackay quake M5.3", F(SANS_B, 12), NAVY)
text(W // 2, 212, "DAY TIME  Kyiv · Hormuz claim · markets fall", F(SANS, 12), GREY, "ma")
text(W - 12, 212, "20:14 UTC  Europa Clipper flyby", F(SANS_B, 12), NAVY, "ra")
d.line([0, 232, W, 232], fill=EMBER, width=3)

# ---------- cards ----------
# (no, kicker, badge, headline, body, source, scene, why)
CARDS = {
1: ("UKRAINE · WAR", "CONFIRMED", "Russian missile hits Kyiv mall roof, 4 dead",
    "Thursday strike on the Obolon mall. Wednesday's barrage killed 25, hit the German embassy and National Opera, 90+ wounded.",
    "BBC · Reuters", "kyiv", "WHY: the capital's civilian core is again the target."),
5: ("MARKETS · CRYPTO", "CONFIRMED", "Bitcoin plunges 14% in a single day",
    "Crypto market value fell below $2 trillion after an NSA warning that AI plus quantum computing could break today's encryption.",
    "Reuters · BBC", "btc", "WHY: a security warning repriced a whole asset class."),
9: ("GAZA · AID", "REPORTED", "Winter storm floods 20,000+ Gaza tents",
    "4,902 families in 67 sites; five children drowned in Khan Younis. 1.4 million people are living in tents.",
    "UN OCHA · CARE", "gaza", "WHY: shelter itself has become the emergency."),
2: ("NEPAL · DISASTER", "OFFICIAL", "Nepal declares 3,915 missing dead",
    "August glacial-flood toll now 5,366 dead, 1,370 still missing, 33,000 affected; rebuilding put at $4.77bn.",
    "Reuters · AP", "nepal", ""),
3: ("IRAN · ENERGY", "CLAIM", "Tanker blast in Hormuz — claim disputed",
    "IRGC says it mined the strait; US officials deny any ship was hit and say the main lane is clear. Oil dipped 2.6% to $84.72.",
    "Reuters", "hormuz", ""),
8: ("GLOBAL · CLIMATE", "OFFICIAL", "Strongest El Niño since 1950, says WMO",
    "The event is under way and lasts until March, bringing heat and flood risks worldwide.",
    "Reuters · UN", "nino", ""),
7: ("SPACE · SCIENCE", "TODAY", "Europa Clipper swings past Earth",
    "20:14 UTC flyby, about 3,200 km over the Atlantic west of Africa, stealing speed for Jupiter.",
    "NASA JPL · BBC Sky at Night", "clipper", ""),
4: ("CHINA · NORTH KOREA", "REPORTED", "Kim ends rare state visit to China",
    "Kim Jong Un headed home by armoured train after tea with Xi Jinping in Tianjin.",
    "Yonhap · Reuters", "train", ""),
11: ("EUROPE · DEFENCE", "OFFICIAL", "Denmark joins French nuclear umbrella",
    "Frederiksen and Macron signed a deterrence declaration in Paris; no French weapons in Denmark, Paris keeps full control.",
    "Reuters · Élysée", "umbrella", ""),
10: ("INDIA · POLITICS", "CONFIRMED", "India passes 850-seat delimitation",
    "Parliament approved the package 177–65, with a 33% women's quota for the 2029 election.",
    "Hindu BusinessLine · ANI", "parliament", ""),
12: ("BRITAIN · CYBER", "OFFICIAL", "UK bans ransom payments by hospitals",
    "Public bodies and critical infrastructure may not pay hackers; large firms must report attacks within 72 hours.",
    "Reuters · BBC", "shield", ""),
6: ("S. KOREA · COURTS", "CONFIRMED", "Kim Keon Hee's 5-year term upheld",
    "The Supreme Court confirmed the sentence on Thursday; her total term stands at 9 years.",
    "Reuters · AP", "court", ""),
13: ("SAUDI ARABIA · SYRIA", "REPORTED", "Syria's navy chief dies at Saudi base",
    "Damascus and Riyadh call it a training accident and opened a joint probe; a Syrian source blames a Houthi strike that wounded 4 in Riyadh.",
    "AP · Reuters", "warship", ""),
}
ORDER = [1, 5, 9, 2, 3, 8, 7, 4, 11, 10, 12, 6, 13]

def scene(kind, x, y, w, h):
    """Flat-vector scene strip, ember palette."""
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    cx, gy = x + w // 2, y + h - 4
    if kind == "kyiv":
        d.rectangle([x + 14, y + 14, x + 92, gy], fill=(120, 116, 110))
        for r in range(3):
            for c in range(4):
                d.rectangle([x + 20 + c * 18, y + 20 + r * 11, x + 30 + c * 18, y + 27 + r * 11], fill=SAND)
        d.line([x + w - 8, y + 4, x + 84, y + 16], fill=EMBER, width=3)
        d.polygon([(x + 78, y + 12), (x + 94, y + 20), (x + 80, y + 24)], fill=RED)
        for i in range(4): d.ellipse([x + 66 + i * 13, y + 2 + (i % 2) * 5, x + 84 + i * 13, y + 16 + (i % 2) * 5], fill=(90, 86, 82))
    elif kind == "btc":
        d.ellipse([cx - 52, y + 3, cx - 8, y + h - 3], fill=GOLD, outline=EMBER, width=3)
        text(cx - 30, y + 6, "B", F(SERIF_B, 30), EMBER, "ma")
        pts = [(cx + 2, y + 8), (cx + 26, y + 14), (cx + 44, y + 10), (cx + 66, y + h - 12)]
        d.line(pts, fill=RED, width=4); d.polygon([(cx + 66, y + h - 6), (cx + 56, y + h - 16), (cx + 74, y + h - 18)], fill=RED)
    elif kind == "gaza":
        d.rectangle([x, gy - 9, x + w, gy], fill=TEAL)
        for i in range(5):
            tx = x + 12 + i * (w - 24) // 5
            d.polygon([(tx, gy - 8), (tx + 22, gy - 26), (tx + 44, gy - 8)], fill=PAPER, outline=NAVY)
        for i in range(6): d.line([x + 16 + i * 26, y + 4, x + 10 + i * 26, y + 16], fill=NAVY, width=2)
    elif kind == "nepal":
        d.polygon([(x + 6, gy), (x + 56, y + 6), (x + 104, gy)], fill=(110, 128, 140))
        d.polygon([(x + 42, y + 20), (x + 56, y + 6), (x + 70, y + 20)], fill=(255, 255, 255))
        d.polygon([(x + 70, gy), (x + 112, y + 14), (x + 150, gy)], fill=(130, 146, 156))
        d.rectangle([x, gy - 8, x + w, gy], fill=TEAL)
        d.polygon([(x + w - 52, gy - 8), (x + w - 34, gy - 24), (x + w - 16, gy - 8)], fill=EMBER2, outline=NAVY)
    elif kind == "hormuz":
        d.rectangle([x, gy - 12, x + w, gy], fill=TEAL)
        d.polygon([(x + 18, gy - 12), (x + 34, gy - 24), (x + w - 40, gy - 24), (x + w - 18, gy - 12)], fill=NAVY)
        d.rectangle([x + 44, gy - 34, x + w - 62, gy - 24], fill=EMBER)
        d.ellipse([x + w - 34, gy - 24, x + w - 18, gy - 8], fill=INK)
        for a in range(0, 360, 60):
            d.line([x + w - 26, gy - 16, x + w - 26 + 12 * math.cos(math.radians(a)), gy - 16 + 12 * math.sin(math.radians(a))], fill=INK, width=3)
    elif kind == "nino":
        d.ellipse([x + 23, y + 5, x + 45, y + 27], fill=GOLD, outline=EMBER, width=3)
        for a in range(0, 360, 45):
            d.line([x + 34 + 14 * math.cos(math.radians(a)), y + 16 + 14 * math.sin(math.radians(a)),
                    x + 34 + 19 * math.cos(math.radians(a)), y + 16 + 19 * math.sin(math.radians(a))], fill=EMBER, width=3)
        for r in range(3):
            pts = [(x + 66 + i * 8, gy - 6 - r * 10 + 4 * math.sin(i / 2.2)) for i in range(16)]
            d.line(pts, fill=TEAL, width=3)
    elif kind == "clipper":
        d.ellipse([x + w - 44, gy - 26, x + w - 18, gy], fill=TEAL, outline=NAVY, width=2)
        d.arc([x + 8, y - 8, x + w - 6, gy + 16], 200, 345, fill=EMBER, width=3)
        d.rectangle([cx - 26, y + 10, cx + 2, y + 22], fill=NAVY)
        d.rectangle([cx - 52, y + 6, cx - 28, y + 26], fill=GOLD)
        d.rectangle([cx + 4, y + 6, cx + 30, y + 26], fill=GOLD)
    elif kind == "train":
        d.line([x + 6, gy - 2, x + w - 6, gy - 2], fill=INK, width=3)
        d.rectangle([x + 22, y + 12, x + w - 30, gy - 10], fill=(52, 64, 52), outline=INK, width=2)
        for i in range(5):
            d.rectangle([x + 32 + i * 26, y + 18, x + 50 + i * 26, y + 30], fill=SAND)
        for i in range(4): d.ellipse([x + 36 + i * 34, gy - 12, x + 48 + i * 34, gy], fill=INK)
    elif kind == "umbrella":
        d.pieslice([cx - 62, y + 2, cx + 62, y + 62], 180, 360, fill=EMBER)
        for i in range(-2, 3): d.line([cx, y + 8, cx + i * 28, y + 32], fill=PAPER, width=2)
        d.line([cx, y + 30, cx, gy - 4], fill=NAVY, width=4)
        d.arc([cx - 10, gy - 14, cx + 2, gy], 0, 180, fill=NAVY, width=4)
    elif kind == "parliament":
        d.rectangle([x + 18, gy - 22, x + w - 18, gy], fill=SAND, outline=NAVY, width=2)
        d.pieslice([cx - 30, y + 2, cx + 30, y + 44], 180, 360, fill=TEAL, outline=NAVY, width=2)
        d.line([cx, y + 2, cx, y - 2], fill=NAVY, width=3)
        for i in range(6): d.line([x + 34 + i * 24, gy - 20, x + 34 + i * 24, gy - 3], fill=NAVY, width=3)
    elif kind == "shield":
        d.polygon([(cx - 30, y + 5), (cx + 30, y + 5), (cx + 30, y + 26), (cx, gy - 2), (cx - 30, y + 26)], fill=NAVY, outline=GOLD, width=3)
        d.rectangle([cx - 11, y + 15, cx + 11, y + 29], fill=GOLD)
        d.arc([cx - 9, y + 4, cx + 9, y + 20], 180, 360, fill=GOLD, width=4)
        d.ellipse([cx - 4, y + 18, cx + 4, y + 26], fill=NAVY)
    elif kind == "court":
        d.polygon([(x + 14, y + 16), (cx, y + 3), (x + w - 14, y + 16)], fill=NAVY)
        for i in range(5): d.rectangle([x + 24 + i * 32, y + 18, x + 34 + i * 32, gy - 6], fill=PAPER, outline=GREY)
        d.rectangle([x + 12, gy - 6, x + w - 12, gy], fill=GREY)
    elif kind == "warship":
        d.rectangle([x, gy - 10, x + w, gy], fill=TEAL)
        d.polygon([(x + 14, gy - 10), (x + 30, gy - 22), (x + w - 34, gy - 22), (x + w - 12, gy - 10)], fill=(90, 100, 110))
        d.rectangle([cx - 16, y + 2, cx + 18, gy - 20], fill=(110, 120, 130))
        d.line([cx + 2, y + 4, cx + 44, y + 1], fill=INK, width=3)
        d.line([x + w - 30, y + 6, x + w - 30, y + 26], fill=NAVY, width=3)
        d.arc([x + w - 40, y + 16, x + w - 20, y + 36], 20, 160, fill=NAVY, width=3)

BADGE_COL = {"CONFIRMED": TEAL, "OFFICIAL": NAVY, "REPORTED": GOLD, "CLAIM": RED, "TODAY": EMBER}

def card(no, x, y, w, h, lead=False):
    kick, badge, head, body, src, sc, why = CARDS[no]
    d.rectangle([x, y, x + w, y + h], fill=PAPER, outline=EMBER if lead else (196, 178, 150), width=3 if lead else 2)
    sh = 44 if lead else 32
    scene(sc, x + 4, y + 4, w - 8, sh)
    d.ellipse([x + 6, y + 6, x + 32, y + 32], fill=EMBER, outline=(255, 255, 255), width=2)
    text(x + 19, y + 9, str(no), F(SANS_B, 15), (255, 255, 255), "ma")
    cy = y + sh + 8
    text(x + 8, cy, kick, F(SANS_B, 10 if lead else 9), EMBER)
    bf = F(SANS_B, 9); bw = d.textlength(badge, font=bf) + 12
    d.rounded_rectangle([x + w - bw - 6, cy - 1, x + w - 6, cy + 15], 7, fill=BADGE_COL[badge])
    text(x + w - bw / 2 - 6, cy + 1, badge, bf, (255, 255, 255), "ma")
    cy += 17
    cy = para(x + 8, cy, head, F(SERIF_B, 18 if lead else 14), w - 16, INK, 21 if lead else 17, 2)
    cy = para(x + 8, cy + 2, body, F(SANS, 11 if lead else 10), w - 16, (52, 46, 40), 14 if lead else 12, 4 if lead else 5)
    if lead and why:
        cy = para(x + 8, cy + 2, why, F(SERIF, 11), w - 16, EMBER, 14, 2)
    text(x + 8, y + h - 16, src, F(SANS_B, 9), GREY)

# ember grid: 3 lead / 5 / 5
gy = 238
for i, no in enumerate(ORDER[:3]): card(no, 8 + i * 338, gy, 330, 196, lead=True)
gy += 204
for i, no in enumerate(ORDER[3:8]): card(no, 8 + i * 203, gy, 196, 168)
gy += 176
for i, no in enumerate(ORDER[8:13]): card(no, 8 + i * 203, gy, 196, 168)
gy += 176  # bottom band starts ~794

# ---------- bottom band: map bottom-left / ALSO / DATE CHECK ----------
BY, BH = gy + 2, H - gy - 10
# map
MX, MW = 8, 302
d.rectangle([MX, BY, MX + MW, BY + BH], fill=NAVY, outline=EMBER, width=3)
text(MX + 10, BY + 6, "WHERE IT HAPPENED", F(SANS_B, 13), GOLD)
LAND = [
 [(-168,66),(-140,70),(-125,72),(-110,68),(-95,69),(-85,66),(-80,73),(-76,62),(-65,60),(-55,52),(-65,45),(-70,42),(-74,39),(-76,35),(-80,32),(-81,26),(-84,30),(-89,29),(-94,29),(-97,26),(-97,22),(-94,18),(-90,21),(-87,21),(-88,16),(-83,9),(-79,9),(-83,15),(-92,15),(-97,16),(-102,18),(-105,20),(-110,24),(-114,29),(-117,33),(-122,37),(-124,46),(-130,54),(-150,60),(-165,60)],
 [(-79,9),(-72,12),(-64,10),(-52,5),(-44,-3),(-35,-8),(-39,-13),(-40,-21),(-48,-26),(-52,-33),(-58,-39),(-65,-41),(-65,-45),(-68,-50),(-69,-54),(-71,-54),(-74,-50),(-73,-44),(-73,-37),(-71,-30),(-70,-20),(-75,-15),(-77,-12),(-80,-5),(-80,1),(-77,4)],
 [(-17,15),(-10,31),(0,36),(10,37),(20,32),(30,31),(33,28),(35,24),(38,20),(40,15),(43,12),(48,11),(51,12),(48,5),(42,-2),(40,-10),(36,-20),(33,-27),(28,-33),(20,-35),(17,-32),(14,-22),(12,-15),(13,-5),(9,0),(9,4),(-7,4),(-13,8)],
 [(-9,43),(-2,44),(0,46),(-2,50),(2,51),(5,53),(8,55),(8,57),(18,56),(21,60),(25,66),(30,70),(45,68),(60,69),(75,72),(90,75),(105,77),(120,73),(140,72),(160,70),(178,66),(170,60),(158,52),(142,50),(140,40),(129,33),(122,31),(120,25),(110,20),(108,12),(104,8),(100,6),(98,10),(94,17),(91,22),(88,22),(80,13),(77,8),(72,20),(66,25),(57,26),(52,26),(50,29),(48,30),(44,29),(42,20),(39,21),(35,28),(34,31),(36,36),(30,36),(27,37),(23,36),(19,40),(15,38),(12,44),(7,44),(3,43),(-2,37),(-6,36),(-9,37)],
 [(113,-22),(114,-28),(115,-34),(118,-35),(124,-33),(130,-32),(136,-35),(140,-38),(145,-38),(150,-37),(153,-30),(153,-25),(146,-19),(143,-11),(142,-11),(136,-12),(132,-11),(126,-14),(122,-17),(118,-20)],
 [(45,-13),(50,-16),(47,-24),(45,-25),(44,-20),(43,-17)],
]
def proj(lon, lat):
    return (MX + 8 + (lon + 180) / 360 * (MW - 16), BY + 30 + (78 - lat) / 138 * (BH - 58))
def inside(lon, lat, poly):
    c = False; j = len(poly) - 1
    for i in range(len(poly)):
        xi, yi = poly[i]; xj, yj = poly[j]
        if ((yi > lat) != (yj > lat)) and (lon < (xj - xi) * (lat - yi) / (yj - yi) + xi): c = not c
        j = i
    return c
lon = -178
while lon < 180:
    lat = -56
    while lat < 78:
        if any(inside(lon, lat, p) for p in LAND):
            px, py = proj(lon, lat); d.ellipse([px - 1.6, py - 1.6, px + 1.6, py + 1.6], fill=(232, 199, 150))
        lat += 4.6
    lon += 4.6
PINS = {1:(36,51),2:(87,31),3:(58,28),4:(117,42),5:(-40,28),6:(130,35),7:(-25,8),
        8:(-150,-5),9:(29,28),10:(76,19),11:(10,59),12:(-6,54),13:(46,20)}
for no, (lo, la) in PINS.items():
    px, py = proj(lo, la)
    d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=EMBER, outline=(255, 255, 255), width=2)
    text(px, py - 7, str(no), F(SANS_B, 10), (255, 255, 255), "ma")
text(MX + 10, BY + BH - 20, "EUROPE 3 · ASIA 4 · MIDDLE EAST 3 · GLOBAL 3", F(SANS_B, 10), GOLD)

# ALSO 14-41, two balanced columns
ALSO = [
 "14 El Salvador moves on gangs · France 24", "15 Pope condemns church arson · AP",
 "16 Nvidia's Huang faces Senate · AP", "17 Gaza force named: 3 join · Reuters",
 "18 Vatican report on abuse victims · Reuters", "19 Yamal out until 2027 · Reuters",
 "20 Nobel peace chair removed · BBC", "21 Sudan: 19m acutely hungry · UN",
 "22 Japan rejects China sea claim · SCMP", "23 Eisenkot coalition talks stall · AP",
 "24 Brent settles at $95.53 · Markets", "25 Sri Lanka flood toll 355 · Wires",
 "26 Chess: Gukesh–Sindarov 4.5–2.5", "27 Fort Hood execution path cleared · AP",
 "28 Mackay quake M5.3, 02:21 UTC · 9 News", "29 Haaland's 100th home goal · Reuters",
 "30 Dončić 45-pt triple-double · FLM", "31 Hyland 0.6s buzzer-beater · FLM",
 "32 Snooker: Trump 6–2, Wu 6–5 · Sportradar", "33 Knight Riders chase 155 · Sportradar",
 "34 Dow +322, seventh rise · Reuters", "35 Gold +1.6% to $3,662/oz · Reuters",
 "36 Sensex -263 before RBI · Hindu BL", "37 Safran buys Theon control €3.9bn",
 "38 Hershey buys BUILT $2.8bn · Reuters", "39 Tech Mahindra: Gemini to 50,000",
 "40 Brain-protein ageing study · Mayo", "41 Colorado snow 5–10in, I-25 · NWS",
]
AX, AW = 318, 484
d.rectangle([AX, BY, AX + AW, BY + BH], fill=PAPER, outline=(196, 178, 150), width=2)
text(AX + 10, BY + 6, "ALSO TODAY — 28 MORE STORIES", F(SANS_B, 13), NAVY)
d.line([AX + 10, BY + 27, AX + AW - 10, BY + 27], fill=EMBER, width=2)
for i, line in enumerate(ALSO):
    col, row = divmod(i, 14)
    text(AX + 10 + col * 240, BY + 32 + row * 13, line, F(SANS, 10), INK)

# DATE CHECK — deliberately left out, not 3 December news
DX, DW = 810, 206
d.rectangle([DX, BY, DX + DW, BY + BH], fill=(253, 240, 236), outline=RED, width=3)
text(DX + DW // 2, BY + 6, "DATE CHECK", F(SANS_B, 15), RED, "ma")
text(DX + DW // 2, BY + 26, "NOT 3 DEC — LEFT OUT", F(SANS_B, 9), RED, "ma")
checks = ["Mauritania migrant boat sank 30 Nov",
          "Copernicus Nov heat record +2.05°C — 2 Dec",
          "Spotify Wrapped / Bad Bunny — 2 Dec",
          "Warren Buffett dies aged 96 — 1 Dec",
          "Michael Caine dies aged 93 — 1 Dec",
          "Kim arrived in Beijing — 1 Dec",
          "FAO food-price report — 2 Dec"]
cy = BY + 44
for c in checks:
    text(DX + 8, cy, "✕", F(SANS_B, 10), RED)
    cy = para(DX + 24, cy, c, F(SANS, 10), DW - 32, INK, 11, 3) + 2

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
