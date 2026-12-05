#!/usr/bin/env python3
"""Render entry.png: Friday 4 December 2026 news edition, ochre + cream, map centre."""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1024
BG = (74, 44, 10)          # dark ochre ground
DARK = (52, 31, 6)         # masthead / ticker
CREAM = (255, 243, 214)    # cards
CREAM2 = (251, 235, 200)   # alternate cards
INK = (43, 26, 5)
RUST = (166, 43, 15)
OCHRE = (196, 128, 32)
MUT = (110, 82, 40)
FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size):
    return ImageFont.truetype(FD + name, size)
FB, FR = "DejaVuSans-Bold.ttf", "DejaVuSans.ttf"
SERIFB = "DejaVuSerif-Bold.ttf"

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

def rr(box, fill, rad=8, outline=None, width=1):
    d.rounded_rectangle(box, radius=rad, fill=fill, outline=outline, width=width)

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines

def pin(cx, cy, n, r=12):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RUST, outline=CREAM, width=2)
    f = F(FB, 12 if n < 10 else 10)
    tw = d.textlength(str(n), font=f)
    d.text((cx - tw / 2, cy - 8), str(n), font=f, fill=(255, 255, 255))

# ---- masthead ----
d.rectangle([0, 0, W, 80], fill=DARK)
d.rectangle([0, 80, W, 84], fill=OCHRE)
d.text((16, 10), "THE DAILY WORLD", font=F(SERIFB, 34), fill=CREAM)
d.text((18, 52), "30 stories  ·  each verified by two sources  ·  pins 1-13 on the map",
       font=F(FR, 13), fill=(232, 200, 140))
dt = "Friday 4 December 2026"
fdt = F(FB, 24)
d.text((W - 16 - d.textlength(dt, font=fdt), 14), dt, font=fdt, fill=(255, 214, 130))
sub = "WORLD EDITION"
d.text((W - 16 - d.textlength(sub, font=F(FB, 13)), 50), sub, font=F(FB, 13), fill=CREAM)

# ---- heroes: (pin, kicker, big, headline, body, source) ----
HEROES = [
 (1, "INDONESIA · PAPUA", "64", "62 dead in Papua, 2 in Kendari",
  "Police said Friday 64 died in all, 69 were injured and 11,111 displaced; Wamena alone "
  "recorded 39 dead. The riots were mainly 1-2 Dec.", "Reuters · AP — OFFICIAL"),
 (5, "IRAN · HORMUZ — CLAIM", "3", "IRGC claims 3 tankers hit mines",
  "Tehran claimed Friday three tankers burned overnight in the strait, two north of Khasab "
  "and one near Musandam. Not independently verified.", "AP · Arab News — CLAIM"),
 (9, "MARKETS · CRYPTO", "$50k", "Bitcoin tests $50,000 on Friday",
  "It traded near $51,100, lowest since Aug 2024; US spot Bitcoin ETFs lost $715.6m on "
  "Thursday. A Friday snapshot, not the close.", "CoinDesk · Reuters — TODAY"),
]
for i, (n, kick, big, head, body, src) in enumerate(HEROES):
    x, y, w, h = 12 + i * 336, 92, 328, 174
    rr([x, y, x + w, y + h], CREAM if i != 1 else (255, 231, 199), 10)
    d.rectangle([x, y, x + w, y + 6], fill=RUST if i == 1 else OCHRE)
    pin(x + 24, y + 30, n, 13)
    d.text((x + 46, y + 20), kick, font=F(FB, 13), fill=RUST)
    fb = F(FB, 40)
    d.text((x + w - 12 - d.textlength(big, font=fb), y + 34), big, font=fb, fill=OCHRE)
    yy = y + 44
    for ln in wrap(head, F(FB, 19), w - 118):
        d.text((x + 14, yy), ln, font=F(FB, 19), fill=INK); yy += 23
    yy = max(yy, y + 92)
    for ln in wrap(body, F(FR, 12.5), w - 28)[:4]:
        d.text((x + 14, yy), ln, font=F(FR, 12.5), fill=INK); yy += 16
    d.text((x + 14, y + h - 20), src, font=F(FB, 11), fill=MUT)

# ---- scenes: (pin, headline, body+source) ----
LEFT = [
 (2, "RUSSIA · SAROV: 5 staff dead",
  "Nuclear-weapons research centre blast Thu night, disclosed Fri; gunpowder charge, radiation normal. Reuters · AP"),
 (3, "UKRAINE: explosives plant hit",
  "Kyiv says Sverdlov plant in Dzerzhinsk struck overnight; 53rd GRAU Arsenal also targeted. Reuters · Ukraine GS"),
 (4, "GAZA: camps 'disaster zones'",
  "Winter committee Fri urged moving to higher ground; 22,500 tents flooded or damaged (Thu figure). Anadolu · ANTARA"),
 (6, "TRANSCRIPT ROW: envoy summoned",
  "UK envoy Nigel Casey in Moscow Fri called Burnham-Macron transcript fake; France protested in Paris. Reuters · AP"),
 (7, "US JOBS: payrolls -6,000 in Nov",
  "Far below +90,000 expected; jobless 4.1% to 4.0% as labour force shrank; Oct revised +144,000. Reuters · BLS"),
]
RIGHT = [
 (8, "INDIA: RBI hikes repo to 6.00%",
  "Up 50bp Fri, MPC voted 5-1; Oct retail inflation 6.09%, above 6% cap; 'calibrated tightening'. RBI · Reuters"),
 (10, "OPENAI: revenue ~$50bn, flat",
  "WSJ Fri: annual revenue to Nov flat ~2 months, ~20% under Q4 target; Nvidia fell ~4% early. WSJ · Investopedia"),
 (11, "SEOUL COURT: Yoon cut to 23 years",
  "Appeals court Fri cut 30 to 23 years in drone-to-North case; Kim Yong-hyun 23y, Yeo In-hyung 10y. Reuters · Yonhap"),
 (12, "N KOREA: nuclear sub near-ready hull",
  "S Korean intel Fri: exterior of first nuclear-powered sub, said 8,700t, in final construction. Reuters · Yonhap"),
 (13, "SAUDI: Houthi missile intercepted",
  "Air defences downed cruise missile toward Riyadh Fri, 2nd night running; Thu debris hurt 4. Al Jazeera · SPA"),
]
def scene_col(items, x):
    for i, (n, head, body) in enumerate(items):
        y, w, h = 274 + i * 67, 332, 62
        rr([x, y, x + w, y + h], CREAM if i % 2 == 0 else CREAM2, 8)
        pin(x + 20, y + 20, n, 11)
        d.text((x + 38, y + 7), head, font=F(FB, 13.5), fill=INK)
        yy = y + 25
        for ln in wrap(body, F(FR, 10.5), w - 50)[:3]:
            d.text((x + 38, yy), ln, font=F(FR, 10.5), fill=(70, 48, 18)); yy += 12
scene_col(LEFT, 12)
scene_col(RIGHT, 680)

# ---- centre map, pins 1-13 ----
mx, my, mw, mh = 352, 274, 320, 330
rr([mx, my, mx + mw, my + mh], (246, 226, 182), 10)
d.text((mx + 14, my + 8), "WHERE IT HAPPENED", font=F(FB, 14), fill=RUST)
d.text((mx + mw - 14 - d.textlength("pins 1-13", font=F(FB, 12)), my + 10),
       "pins 1-13", font=F(FB, 12), fill=MUT)
# stylised continents (ochre blobs on cream)
LAND = [
 [(372, 340), (408, 322), (448, 330), (452, 362), (430, 392), (402, 398), (380, 378)],      # N America
 [(420, 420), (448, 414), (458, 448), (442, 500), (424, 512), (414, 462)],                  # S America
 [(478, 330), (512, 320), (528, 342), (505, 362), (480, 358)],                              # Europe
 [(488, 378), (532, 372), (548, 412), (528, 478), (500, 486), (484, 430)],                  # Africa
 [(520, 322), (600, 312), (648, 340), (640, 392), (596, 420), (560, 448), (540, 402), (518, 360)],  # Asia
 [(596, 478), (640, 470), (652, 500), (618, 522), (596, 508)],                              # Australia
 [(560, 448), (582, 452), (578, 486), (562, 478)],                                          # SE Asia
]
for poly in LAND:
    d.polygon(poly, fill=(206, 150, 66), outline=(150, 100, 34))
for gy in range(330, 580, 42):   # graticule hints
    d.line([mx + 10, gy, mx + mw - 10, gy], fill=(226, 198, 142), width=1)
PINS = {1: (620, 450), 2: (548, 338), 3: (522, 354), 4: (536, 398), 5: (568, 414),
        6: (486, 344), 7: (424, 376), 8: (578, 438), 9: (468, 428), 10: (398, 398),
        11: (628, 392), 12: (624, 366), 13: (548, 428)}
for n, (px, py) in PINS.items():
    pin(px, py, n, 11)
d.text((mx + 14, my + mh - 24), "1 Papua · 5 Hormuz CLAIM · 9 Bitcoin $50k test",
       font=F(FB, 11.5), fill=INK)

# ---- ALSO TODAY: 17 items, total 30 stories ----
ALSO = [
 "OECD raises global growth to 3.2% in 2026, 3.3% in 2027-28, published Fri — OECD · Reuters",
 "EU anti-subsidy duties Fri: China tyres 23.89-24.01%, thermal paper 28.8-70.5%, 5 years — Reuters · MLex",
 "Mercosur leaders meet in Montevideo Fri amid Milei-Lula tension over trade talks — Reuters · CNA",
 "Abby Choi's ex-husband and 2 ex-in-laws guilty Fri in Hong Kong, life sentences — AP · BBC",
 "Ethiopia parliament Fri: amended constitution in force 8 Dec; passed Thu 3 Dec — Abay Times · EBC",
 "France and UK lead Paris 'shadow fleet' talks Fri, ~40 countries, sanctions plan — Reuters · Le Monde",
 "Estonia FM Tsahkna Fri: would close Baltic Sea to Russia if it attacks EU/NATO — RND · DW",
 "Kyiv mayor Fri declares mourning; city at times 700MW of 1,600MW needed — Reuters · SRN",
 "Bodies of 4 Syrian officers reach Damascus Fri; died Thu in Saudi Arabia — SANA · MEE",
 "Trump Fri: Putin not expected at Florida G20 14-15 Dec; Russia sends senior official — AP · NYP",
 "John Bolton sentencing Fri 09:30 EST; prosecutors seek 5 years + $2.25m fine — Reuters · AP",
 "Japan weighs 5-year defence budget ~¥70tn ($439bn) vs ¥43tn plan; not final — Reuters · Traders Union",
 "France Fri to back EU authorisation of Tesla assisted driving, vote 15 Dec — Reuters · CryptoBriefing",
 "Six EU public banks plan at least €500m defence infrastructure funds for 2027 — Reuters · Euronext",
 "Tesla sends assisted-driving upgrade to some China models Fri; ready in 2-6 weeks — Reuters · CarNewsChina",
 "Kioxia files draft US listing Fri; buyback up to 25% of shares, ¥2.2tn — Reuters · Morningstar",
 "AirAsia Fri: carbon surcharge RM2-RM15 on international flights from 15 Jan — Reuters · AFP",
]
d.text((12, 612), "ALSO TODAY — 17 MORE, VERIFIED FRIDAY", font=F(FB, 15), fill=(255, 214, 130))
d.text((W - 12 - d.textlength("stories 14-30", font=F(FB, 12)), 614),
       "stories 14-30", font=F(FB, 12), fill=(232, 200, 140))
for i, txt in enumerate(ALSO):
    cx, cy = 12 + (i % 3) * 336, 636 + (i // 3) * 48
    rr([cx, cy, cx + 328, cy + 44], CREAM if i % 2 == 0 else CREAM2, 7)
    d.ellipse([cx + 8, cy + 8, cx + 16, cy + 16], fill=OCHRE)
    yy = cy + 5
    for ln in wrap(txt, F(FR, 11), 328 - 30)[:3]:
        d.text((cx + 22, yy), ln, font=F(FR, 11), fill=INK); yy += 13

# ---- DATE CHECK (Thu 3 Dec quarantine, 2 lines) ----
rr([12, 926, 1012, 966], (255, 231, 199), 7)
d.text((22, 931), "DATE CHECK — Thu 3 Dec, NOT Friday news:  González back in Venezuela · Carney: Canada to miss 2030 target · Kyiv mall attack killed 4",
       font=F(FR, 11), fill=INK)
d.text((22, 948), "Nepal 3,915 declared dead · 1-tanker Hormuz claim · Riyadh debris hurt 4 · 22,500 Gaza tents · UBS 3,302 billionaires · Europa Clipper",
       font=F(FR, 11), fill=MUT)

# ---- ticker ----
d.rectangle([0, 974, W, 1014], fill=DARK)
tick = "PAPUA 64 DEAD  •  HORMUZ CLAIM: 3 TANKERS  •  BITCOIN ~$51,100  •  PAYROLLS -6,000  •  RBI 6.00%"
ft = F(FB, 14)
d.text(((W - d.textlength(tick, font=ft)) / 2, 985), tick, font=ft, fill=(255, 214, 130))

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
