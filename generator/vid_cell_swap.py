#!/usr/bin/env python3
"""What if every cell in your body got replaced? (Ship of Theseus). Facts: ~30 trillion human cells in an adult;
~330 billion cells replaced per day (~3.8 million a second); red + white blood cells ~90% of the cells turned over
by number, gut epithelial cells ~12%; gut lining replaced every few days; cell count turns over roughly every 80
days, body mass roughly every 1.5 years, not every 7 years (Sender & Milo 2021, Nature Medicine; Weizmann Institute
'Cell Replacement by the Numbers'). Red blood cells live about 120 days (Stanford Blood Center). Heart muscle cells
renew ~1% a year at 25 and ~0.45% at 75; fewer than 50% are renewed in a lifetime (Bergmann et al. 2009, Science,
via BMJ Heart blog). Twist: carbon-14 'bomb pulse' dating shows >99% of neocortex neurons are generated before birth,
average age 0.0 +/- 0.4 yr relative to the person (Bhardwaj et al. 2006, PNAS; PMC1567859), and lens-nucleus
crystallins form almost entirely around the time of birth (Lynnerup et al. 2008, PLoS ONE)."""
import math
import numpy as np
from PIL import Image, ImageDraw
import engine as E
from engine import YEL, WHITE, OUTL, W, H, title, draw_char, comp, ease_back, ease_out, clamp, text_sprite

TW = 53.0
RED = (230, 70, 70)
NEW = (120, 220, 150)
OLD = (200, 170, 120)

_txt = {}
def label(txt, size=56, col=WHITE):
    k = (txt, size, col)
    if k not in _txt: _txt[k] = text_sprite([(txt, col)], size, stroke=8)
    return _txt[k]

def top_label(frame, txt, y=380, col=YEL, size=68):
    l = label(txt, size, col)
    comp(frame, l, 540 - l.width / 2, y)

def lab_at(frame, txt, x, y, col=WHITE, size=52):
    l = label(txt, size, col); comp(frame, l, x - l.width / 2, y - l.height / 2)

def mini(frame, kind, x, y, size, T, state=1, look=(0, 0.2), talk=0.0):
    size = max(2, int(size))
    spr = draw_char(kind, size, T, talk, False, look, state)
    comp(frame, spr, x - size / 2, y - size / 2)

def cell(d, x, y, r, col):
    d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=OUTL, width=4)
    d.ellipse([x - r * 0.35, y - r * 0.35, x + r * 0.35, y + r * 0.35], fill=tuple(max(0, c - 70) for c in col))

# ---------------------------------------------------------------- props
def ship(d, x, y, frac, T):
    """Wooden boat whose planks turn new (green-ish) left to right as frac goes 0..1."""
    y = y + 8 * math.sin(T * 2)
    n = 8
    for i in range(n):
        x0 = x - 320 + i * 80
        col = (110, 190, 130) if i < frac * n else (170, 120, 70)
        d.polygon([(x0, y), (x0 + 80, y), (x0 + 80 - (20 if i == n - 1 else 0), y + 130),
                   (x0 + (20 if i == 0 else 0), y + 130)], fill=col, outline=OUTL)
        d.line([(x0, y), (x0, y + 130)], fill=OUTL, width=4)
    d.line([(x - 320, y), (x + 320, y), (x + 300, y + 130), (x - 300, y + 130), (x - 320, y)], fill=OUTL, width=7)
    d.line([(x, y), (x, y - 360)], fill=OUTL, width=12)
    d.polygon([(x + 10, y - 340), (x + 10, y - 60), (x + 240, y - 60)], fill=WHITE, outline=OUTL)

def theseus_props(frame, d, T, sc):
    lt = T - sc["s"]
    d.rectangle([0, 1180, W, 1330], fill=(60, 130, 200))
    ship(d, 540, 1050, clamp((lt - 0.8) / 3.5), T)
    if 0.4 < lt <= 4.6: top_label(frame, "NEW PLANK, NEW PLANK...", 400, WHITE, 62)
    if lt > 4.6: top_label(frame, "SAME SHIP?", 390, YEL, 96)

rng = np.random.default_rng(3)
GRID = [(int(x), int(y)) for x, y in zip(rng.uniform(140, 940, 70), rng.uniform(520, 1250, 70))]

def count_props(frame, d, T, sc):
    lt = T - sc["s"]
    n = int(len(GRID) * ease_out(clamp((lt - 0.2) / 2.5)))
    for i, (x, y) in enumerate(GRID[:n]):
        cell(d, x, y + 6 * math.sin(T * 2 + i), 34, OLD if i % 3 else (240, 190, 150))
    v = int(30 * ease_out(clamp((lt - 0.3) / 2.2)))
    lab_at(frame, f"{v} TRILLION", 540, 440, YEL, 100)

def swap_props(frame, d, T, sc):
    lt = T - sc["s"]
    for i, (x, y) in enumerate(GRID):
        k = (i * 37) % 70
        on = (int(T * 12) + k) % 70 < 4
        flip = ((lt * 6 + k) % 70) < lt * 2
        cell(d, x, y, 40 if on else 34, NEW if flip or on else OLD)
    per_s = int(3.8 * ease_out(clamp((lt - 0.3) / 2.0)) * 10) / 10
    lab_at(frame, "330 BILLION A DAY", 540, 400, YEL, 80)
    if lt > 2.4:
        d.rounded_rectangle([170, 1280, 910, 1370], radius=28, fill=(30, 30, 50), outline=OUTL, width=5)
        lab_at(frame, f"{per_s} MILLION EVERY SECOND", 540, 1325, WHITE, 50)

def rbc(d, x, y, r, a=0):
    d.ellipse([x - r, y - r * 0.8, x + r, y + r * 0.8], fill=RED, outline=OUTL, width=5)
    d.ellipse([x - r * 0.45, y - r * 0.3, x + r * 0.45, y + r * 0.3], fill=(190, 40, 50))

def blood_props(frame, d, T, sc):
    lt = T - sc["s"]
    d.rounded_rectangle([-20, 700, 1100, 1160], radius=200, fill=(120, 30, 40), outline=OUTL, width=8)
    for k in range(9):
        x = (k * 150 + lt * 220) % 1300 - 110
        y = 930 + 120 * math.sin(k * 1.7)
        rbc(d, x, y, 60)
    if lt > 0.5: top_label(frame, "~90% ARE BLOOD CELLS", 400, YEL, 66)
    if lt > 3.0:
        d.rounded_rectangle([220, 1220, 860, 1330], radius=28, fill=(30, 30, 50), outline=OUTL, width=5)
        lab_at(frame, "LIFESPAN: ~120 DAYS", 540, 1275, WHITE, 54)

def gut_props(frame, d, T, sc):
    lt = T - sc["s"]
    base = 1180
    d.rectangle([60, base, 1020, base + 60], fill=(200, 120, 120), outline=OUTL, width=6)
    for k in range(8):
        x = 120 + k * 120
        g = 1.0 if (int(lt * 1.4) + k) % 4 else ease_back(((lt * 1.4) % 1))
        h = 330 * min(1.0, g)
        d.rounded_rectangle([x - 40, base - h, x + 40, base + 10], radius=40, fill=(240, 160, 160), outline=OUTL,
                            width=5)
    if lt > 0.5: top_label(frame, "GUT LINING", 400, WHITE, 80)
    if lt > 2.0: lab_at(frame, "NEW EVERY FEW DAYS", 540, 560, YEL, 70)

def myth_props(frame, d, T, sc):
    lt = T - sc["s"]
    # calendar flip
    d.rounded_rectangle([230, 620, 850, 1100], radius=30, fill=WHITE, outline=OUTL, width=8)
    d.rounded_rectangle([230, 620, 850, 730], radius=30, fill=RED, outline=OUTL, width=8)
    if lt < 2.4:
        lab_at(frame, "7 YEARS", 540, 900, OUTL, 84)
        if lt > 1.2:
            d.line([(270, 830), (810, 980)], fill=RED, width=20)
    else:
        lab_at(frame, "~80 DAYS", 540, 900, (40, 140, 70), 84)
    if lt > 3.0: lab_at(frame, "CELL COUNT RENEWED", 540, 1220, YEL, 60)
    top_label(frame, "THE 7-YEAR MYTH", 400, WHITE, 70)

def heart_props(frame, d, T, sc):
    lt = T - sc["s"]
    beat = 1 + 0.06 * max(0, math.sin(T * 7))
    mini(frame, "heart", 540, 900, 420 * beat, T)
    if lt > 0.5: top_label(frame, "HEART MUSCLE", 400, WHITE, 76)
    if lt > 2.4:
        d.rounded_rectangle([200, 1210, 880, 1320], radius=28, fill=(30, 30, 50), outline=OUTL, width=5)
        lab_at(frame, "~1% A YEAR, OR LESS", 540, 1265, YEL, 58)

def eye(d, cx, cy, r, T):
    d.ellipse([cx - r * 1.6, cy - r, cx + r * 1.6, cy + r], fill=WHITE, outline=OUTL, width=9)
    d.ellipse([cx - r * 0.75, cy - r * 0.75, cx + r * 0.75, cy + r * 0.75], fill=(90, 150, 90), outline=OUTL, width=6)
    d.ellipse([cx - r * 0.35, cy - r * 0.35, cx + r * 0.35, cy + r * 0.35], fill=OUTL)
    d.ellipse([cx - r * 0.3, cy - r * 0.45, cx - r * 0.05, cy - r * 0.2], fill=WHITE)

def twist_props(frame, d, T, sc):
    lt = T - sc["s"]
    eye(d, 540, 1040, 150, T)
    if lt > 0.5: top_label(frame, "AS OLD AS YOU", 400, YEL, 80)
    if lt > 1.4:
        d.rounded_rectangle([250, 1230, 830, 1320], radius=28, fill=(30, 30, 50), outline=OUTL, width=5)
        lab_at(frame, "MADE BY BIRTH", 540, 1275, WHITE, 52)

S = [
    dict(id="intro", s=0.0, e=4.0),
    dict(id="theseus", s=4.0, e=11.0, bg="day", clock="THE PUZZLE", props=theseus_props,
         narr="Replace every plank of a ship. Is it still the SAME SHIP? Now try it on YOU.", n_at=4.2,
         narr_y=1530),
    dict(id="count", s=11.0, e=18.0, bg="night", clock="HEAD COUNT", props=count_props,
         narr="Your body has about 30 TRILLION human cells.", n_at=11.2, narr_y=1530),
    dict(id="swap", s=18.0, e=25.0, bg="night", clock="EVERY DAY", props=swap_props,
         narr="About 330 BILLION of them get replaced EVERY DAY.", n_at=18.2, narr_y=1530),
    dict(id="blood", s=25.0, e=32.0, bg="night", clock="TOP SWAPPERS", props=blood_props,
         narr="Most are BLOOD cells. A red blood cell lasts only about 120 DAYS.", n_at=25.2, narr_y=1530),
    dict(id="gut", s=32.0, e=39.0, bg="night", clock="FAST LANE", props=gut_props,
         narr="Your GUT lining gets rebuilt every FEW DAYS.", n_at=32.2, narr_y=1530),
    dict(id="myth", s=39.0, e=46.0, bg="night", clock="MYTH CHECK", props=myth_props,
         narr="Forget the 7-YEAR myth. Your cell COUNT turns over in about 80 DAYS.", n_at=39.2,
         narr_y=1530),
    dict(id="heart", s=46.0, e=TW, bg="night", clock="THE HOLDOUTS", props=heart_props,
         narr="Not your HEART: fewer than HALF its muscle cells are ever replaced.", n_at=46.2,
         narr_y=1530),
    dict(id="twist", s=TW, e=60.0, bg="twist", clock="PLOT TWIST", twist=True, props=twist_props,
         narr="Twist: your CORTEX neurons and EYE LENS core are as OLD as YOU!",
         n_at=TW + 0.2, narr_y=1530, say="Still ME!", say_at=TW + 3.6, pitch=620),
    dict(id="outro", s=60.0, e=65.0),
]

def intro_extra(frame, d, T):
    if T >= 1.7:
        p = min(ease_back((T - 1.7) / 0.5), 1.15)
        for i, dx in enumerate((-160, 0, 160)):
            on = int(T * 3 + i) % 2 == 0
            cell(d, 540 + dx, 1320, max(2, int(60 * p)), NEW if on else OLD)

cfg = dict(
    total=65.0, scenes=S,
    intro=dict(lines=[
        (title([("WHAT IF", YEL)], 220), 440, 0.2, "pop"),
        (title([("EVERY CELL IN", WHITE)], 120), 650, 0.75, "right"),
        (title([("YOUR BODY", WHITE)], 130), 790, 1.05, "left"),
        (title([("GOT REPLACED?", YEL)], 130), 950, 1.35, "pop"),
    ], extra=intro_extra),
    outro=dict(lines=[(title([("Are ", WHITE), ("YOU", YEL), (" still", WHITE)], 96), 470, 0.15),
                      (title([("the same you?", WHITE)], 96), 600, 0.45)],
               row=[("kid", 1), ("heart", 1), ("uncle", 1), ("cat", 1), ("kid", "puff")]),
    music=[dict(t0=0.2, t1=4.0, drums=False), dict(t0=4.0, t1=25.0, melody=True),
           dict(t0=25.0, t1=46.0), dict(t0=46.0, t1=TW - 0.15, drums=False, minor=True),
           dict(t0=TW + 2.0, t1=65.0, melody=True)],
    drones=[dict(t0=46.2, dur=6.5, g=0.05), dict(t0=TW, dur=7.0, g=0.08)],
    fx=[("waves", 4.2, 0.15, dict(dd=6.0)), ("pop", 5.5, 0.2), ("pop", 6.5, 0.2), ("pop", 7.5, 0.2),
        ("ding", 9.0, 0.2), ("tick", 12.0, 0.2), ("tick", 13.0, 0.2), ("ding", 14.0, 0.2),
        ("click", 19.0, 0.2), ("click", 19.5, 0.2), ("click", 20.0, 0.2), ("click", 20.5, 0.2),
        ("heartbeat", 25.5, 0.15, dict(dd=6.0, bpm=80)), ("scratch", 40.6, 0.2), ("ding", 41.6, 0.25),
        ("heartbeat", 46.2, 0.25, dict(dd=6.5, bpm=70)), ("pop", TW + 0.6, 0.25)],
)

if __name__ == "__main__":
    E.main(cfg, "what_if_every_cell_in_your_body_got_replaced")
