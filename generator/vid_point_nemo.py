#!/usr/bin/env python3
"""What if you were born at Point Nemo? Facts (checked 2026-11-30):
- Oceanic pole of inaccessibility, South Pacific, ~48.9 S 123.4 W; 2,688 km from the nearest land: Ducie Island
  (Pitcairn Is.), Motu Nui (off Easter Island), Maher Island (Antarctica) (Guinness, Live Science).
- 2,688 km > Delhi-Kanyakumari (~2,280 km great-circle).
- When the ISS passes overhead (~400-420 km up), its crew are the closest humans (Sky at Night).
- About 4 km deep (Live Science, Geographical). In/at the edge of the South Pacific Gyre, an 'ocean desert' with
  ultra-low nutrients and very little life (Max Planck Society 2019, UT Marine Science Institute).
- Found 1992 by survey engineer Hrvoje Lukatela with computer software; Nemo = Latin 'no one', Jules Verne's captain.
- Spacecraft cemetery: more than 260 spacecraft dropped in the wider area 1971-2016 (UTMSI; newer outlets ~300);
  Mir re-entered 23 March 2001 (NASA).
- Twist: the ISS is planned to be brought down over the remote South Pacific around 2030-31 with the SpaceX US
  Deorbit Vehicle (NASA 2024; GAO 2026). Target not formally fixed -> 'planned', 'remote South Pacific'.
- High seas: no country owns it (UNCLOS EEZ max 200 nmi)."""
import math
import numpy as np
from PIL import Image
import engine as E
from engine import YEL, WHITE, OUTL, title, draw_char, comp, paste_c, ease_back, ease_out, clamp, text_sprite

TW = 56.0

_txt = {}
def label(txt, size=56, col=WHITE, stroke=8):
    k = (txt, size, col, stroke)
    if k not in _txt: _txt[k] = text_sprite([(txt, col)], size, stroke=stroke)
    return _txt[k]

def center_label(frame, txt, x, y, col=YEL, size=64, stroke=8):
    l = label(txt, size, col, stroke)
    comp(frame, l, x - l.width / 2, y - l.height / 2)

def mini(frame, kind, x, y, size, T, state=1, look=(0, 0.2)):
    spr = draw_char(kind, size, T, 0, False, look, state)
    comp(frame, spr, x - size / 2, y - size / 2)

def boat(d, x, y, s=1.0, T=0.0):
    y = y + 8 * math.sin(T * 2.2)
    d.polygon([(x - 150 * s, y), (x + 150 * s, y), (x + 105 * s, y + 70 * s), (x - 105 * s, y + 70 * s)],
              fill=(200, 80, 60), outline=OUTL)
    d.line([(x - 150 * s, y), (x + 150 * s, y), (x + 105 * s, y + 70 * s), (x - 105 * s, y + 70 * s),
            (x - 150 * s, y)], fill=OUTL, width=5)

def waves_line(d, y, T, col=(70, 150, 215)):
    pts = [(x, y + 12 * math.sin(x / 60 + T * 2.5)) for x in range(0, 1081, 30)]
    d.polygon(pts + [(1080, 1920), (0, 1920)], fill=col)

def iss(d, x, y, s=1.0):
    d.rectangle([x - 130 * s, y - 8 * s, x + 130 * s, y + 8 * s], fill=(190, 190, 200), outline=OUTL, width=3)
    for dx in (-110, -70, 70, 110):
        d.rectangle([x + (dx - 16) * s, y - 70 * s, x + (dx + 16) * s, y + 70 * s], fill=(60, 90, 170),
                    outline=OUTL, width=3)
    d.rounded_rectangle([x - 40 * s, y - 20 * s, x + 40 * s, y + 20 * s], radius=10 * s, fill=WHITE, outline=OUTL,
                        width=3)

def pin(d, x, y, col=(230, 60, 60)):
    d.ellipse([x - 22, y - 60, x + 22, y - 16], fill=col, outline=OUTL, width=4)
    d.polygon([(x - 16, y - 28), (x + 16, y - 28), (x, y)], fill=col, outline=OUTL)
    d.ellipse([x - 8, y - 46, x + 8, y - 30], fill=WHITE)

# ---------------------------------------------------------------- scene props
def where(frame, d, T, sc):
    lt = T - sc["s"]
    d.ellipse([140, 560, 940, 1360], fill=(50, 120, 200), outline=OUTL, width=8)
    # a few land blobs at the edges
    d.ellipse([170, 700, 300, 900], fill=(110, 180, 90), outline=OUTL, width=4)   # Australia-ish
    d.ellipse([760, 620, 900, 980], fill=(110, 180, 90), outline=OUTL, width=4)   # S. America-ish
    d.chord([250, 1180, 830, 1500], 180, 360, fill=(240, 248, 255), outline=OUTL, width=4)  # Antarctica
    p = ease_back(clamp((lt - 1.2) / 0.5))
    if p > 0: pin(d, 560, 940 - 40 * (1 - p))
    if lt > 1.8: center_label(frame, "POINT NEMO", 560, 1000, YEL, 54)

def distance(frame, d, T, sc):
    lt = T - sc["s"]
    p = ease_out(clamp((lt - 0.5) / 1.6))
    x1 = 120 + 840 * p
    d.line([(120, 640), (x1, 640)], fill=YEL, width=10)
    d.line([(120, 610), (120, 670)], fill=YEL, width=10)
    if p > 0.98: d.line([(960, 610), (960, 670)], fill=YEL, width=10)
    center_label(frame, "2,688 KM", 540, 570, YEL, 72)
    if lt > 2.8:
        q = 840 * 2280 / 2688
        d.line([(120, 760), (120 + q, 760)], fill=WHITE, width=8)
        center_label(frame, "DELHI - KANYAKUMARI", 120 + q / 2, 820, WHITE, 42)
        center_label(frame, "~2,280 KM", 120 + q / 2, 880, WHITE, 42)
    boat(d, 540, 1210, 0.9, T)

def neighbours(frame, d, T, sc):
    lt = T - sc["s"]
    rows = [("DUCIE ISLAND", (110, 180, 90)), ("EASTER ISLAND", (110, 180, 90)), ("ANTARCTICA", (240, 248, 255))]
    for i, (nm, col) in enumerate(rows):
        t0 = 0.6 + i * 1.0
        if lt < t0: continue
        p = ease_back(clamp((lt - t0) / 0.4))
        y = 390 + i * 90
        d.ellipse([120, y - 30 * p, 220, y + 30 * p], fill=col, outline=OUTL, width=4)
        center_label(frame, nm, 540, y, YEL if i == 2 else WHITE, 50)

def kid_pos(T):
    return (540, 1130 + 8 * math.sin(T * 2.2), 340)

def kid_boat(frame, d, T, sc):
    boat(d, 540, 1250, 1.0, T)

def astro(frame, d, T, sc):
    lt = T - sc["s"]
    x = -200 + 260 * lt
    iss(d, x, 520, 0.9)
    d.line([(540, 640), (540, 1080)], fill=YEL, width=6)
    center_label(frame, "~400 KM UP", 780, 860, YEL, 56)
    waves_line(d, 1250, T)
    boat(d, 540, 1190, 0.6, T)

def desert(frame, d, T, sc):
    lt = T - sc["s"]
    d.line([(160, 420), (160, 1240)], fill=YEL, width=8)
    for y in (420, 1240): d.line([(130, y), (190, y)], fill=YEL, width=8)
    center_label(frame, "~4 KM", 300, 830, YEL, 64)
    # floating 'nutrient' specks: very few
    for i in range(5):
        x = 400 + (i * 137 + lt * 30) % 600
        y = 500 + (i * 211) % 600
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(150, 220, 160))

def nemo_name(frame, d, T, sc):
    lt = T - sc["s"]
    d.rounded_rectangle([190, 430, 890, 860], radius=24, fill=(30, 40, 60), outline=OUTL, width=8)
    d.rectangle([500, 860, 580, 940], fill=(60, 60, 70), outline=OUTL, width=5)
    d.rounded_rectangle([380, 940, 700, 970], radius=10, fill=(60, 60, 70), outline=OUTL, width=5)
    center_label(frame, "1992", 540, 540, WHITE, 64)
    if lt > 2.5:
        center_label(frame, "NEMO =", 540, 660, WHITE, 60)
        center_label(frame, "'NO ONE'", 540, 760, YEL, 72)

def cemetery(frame, d, T, sc):
    lt = T - sc["s"]
    waves_line(d, 1250, T, (40, 110, 190))
    for i in range(4):
        t0 = i * 1.4
        q = (lt - t0) / 1.6
        if q < 0 or q > 1.2: continue
        x = 200 + i * 220 + 120 * q
        y = 300 + 950 * min(q, 1)
        if q < 1:
            d.line([(x - 60, y - 90), (x, y)], fill=(255, 170, 60), width=14)
            d.rounded_rectangle([x - 26, y - 26, x + 26, y + 26], radius=8, fill=(200, 200, 210), outline=OUTL,
                                width=4)
    center_label(frame, "260+", 540, 560, YEL, 110)
    center_label(frame, "SINCE 1971", 540, 670, WHITE, 52)

def twist_props(frame, d, T, sc):
    lt = T - sc["s"]
    waves_line(d, 1250, T, (40, 110, 190))
    p = ease_out(clamp((lt - 0.8) / 3.5))
    iss(d, 540 + 200 * p, 450 + 650 * p, 1.1 - 0.4 * p)
    if p > 0.2:
        d.line([(540 + 200 * p - 80, 450 + 650 * p - 110), (540 + 200 * p - 10, 450 + 650 * p - 15)],
               fill=(255, 170, 60), width=12)
    if lt > 4.0:
        center_label(frame, "~2030-31", 300, 640, YEL, 72)

S = [
    dict(id="intro", s=0.0, e=4.0),
    dict(id="where", s=4.0, e=10.5, bg="space", clock="SOUTH PACIFIC", props=where,
         narr="Point NEMO: the spot in the ocean FARTHEST from any land on Earth.", n_at=4.2),
    dict(id="dist", s=10.5, e=17.0, bg="ocean", clock="2,688 KM", props=distance,
         narr="The nearest land is 2,688 KM away. Farther than DELHI to KANYAKUMARI!", n_at=10.7),
    dict(id="neigh", s=17.0, e=23.5, bg="ocean", clock="NEIGHBOURS", char="kid", pos=kid_pos,
         props=kid_boat, look=(0, -0.3),
         narr="Your closest 'neighbours': tiny DUCIE Island, EASTER Island... and ANTARCTICA.", n_at=17.2,
         say="Hello? ANYONE?", say_at=20.2, pitch=520, props_after=neighbours),
    dict(id="astro", s=23.5, e=30.0, bg="space", clock="ISS OVERHEAD", props=astro,
         narr="When the SPACE STATION flies over, the nearest humans are ~400 KM UP!", n_at=23.7),
    dict(id="desert", s=30.0, e=36.5, bg="sea", clock="OCEAN DESERT", char="fish", pos=(640, 1000, 360),
         props=desert, look=(-0.3, 0),
         narr="Below you: ~4 KM of water, so low in nutrients it's called an 'OCEAN DESERT'.", n_at=30.2,
         say="So LONELY...", say_at=33.2, pitch=600),
    dict(id="name", s=36.5, e=43.0, bg="night", clock="FOUND BY COMPUTER", props=nemo_name,
         narr="A survey engineer found it with SOFTWARE in 1992. NEMO is Latin for 'NO ONE'.", n_at=36.7),
    dict(id="cem", s=43.0, e=49.5, bg="ocean", clock="CEMETERY", props=cemetery,
         narr="It's a SPACECRAFT CEMETERY: 260+ dropped in this area since 1971.", n_at=43.2),
    dict(id="mir", s=49.5, e=TW, bg="space", clock="23 MARCH 2001", char="uncle", pos=(540, 1100, 380),
         look=(0.3, -0.6),
         narr="Even Russia's MIR space station came down out here, in 2001.", n_at=49.7,
         say="Fireworks? FREE?", say_at=52.4, pitch=300),
    dict(id="twist", s=TW, e=64.0, bg="space", clock="WAIT...", props=twist_props, twist=True,
         narr="Twist: even the SPACE STATION is planned to end up out here, around 2030-31.",
         n_at=56.9),
    dict(id="outro", s=64.0, e=69.0),
]

def mir_props(frame, d, T, sc):
    lt = T - sc["s"]
    waves_line(d, 1250, T, (40, 110, 190))
    for i in range(6):
        q = ((lt * 0.6 + i * 0.17) % 1.0)
        x = 650 + i * 60 - 300 * q
        y = 380 + 500 * q
        d.line([(x + 50, y - 70), (x, y)], fill=(255, 190, 80), width=10)
        d.ellipse([x - 10, y - 10, x + 10, y + 10], fill=(255, 240, 200))
S[8]["props"] = mir_props
S[8]["props_after"] = lambda frame, d, T, sc: boat(d, 540, 1230, 1.0, T)

def intro_extra(frame, d, T):
    if T >= 1.9:
        p = ease_back((T - 1.9) / 0.4)
        if p > 0:
            spr = draw_char("kid", 300, T, 0, False, (0, 0), 1)
            paste_c(frame, spr, 540, 1350, p)
            boat(d, 540, 1470, 0.9 * min(1, p), T)

cfg = dict(
    total=69.0, scenes=S,
    intro=dict(lines=[
        (title([("WHAT IF", YEL)], 220), 520, 0.2, "pop"),
        (title([("YOU WERE BORN", WHITE)], 120), 730, 0.75, "right"),
        (title([("AT POINT", WHITE)], 140), 870, 1.05, "left"),
        (title([("NEMO?", YEL)], 150), 1030, 1.5, "pop"),
    ], extra=intro_extra),
    outro=dict(lines=[(title([("Would ", WHITE), ("YOU", YEL), (" live", WHITE)], 90), 450, 0.15),
                      (title([("at Point Nemo?", WHITE)], 90), 570, 0.45)],
               row=[("kid", 1), ("fish", 1), ("whale", 1), ("earth", 0), ("rocket", 1)]),
    music=[dict(t0=0.2, t1=4.0, drums=False), dict(t0=4.0, t1=TW - 0.15, melody=True),
           dict(t0=64.0, t1=69.0, melody=True)],
    fx=[("pop", 5.4, 0.3), ("waves", 10.6, 0.35, dict(dd=6.0)), ("seagulls", 17.4, 0.2),
        ("whoosh", 24.5, 0.3), ("underwater", 30.1, 0.35, dict(dd=6.0)), ("click", 37.0, 0.3),
        ("whoosh", 43.5, 0.3), ("splash", 45.0, 0.3), ("rumble", 49.8, 0.25, dict(dd=4.0)),
        ("splash", 61.5, 0.45)],
)

if __name__ == "__main__":
    E.main(cfg, "what_if_point_nemo")
