#!/usr/bin/env python3
"""What if you got Rs 1 lakh crore but had to spend it in 24 hours?"""
import math
import numpy as np
from PIL import Image, ImageDraw
import engine as E
from engine import YEL, WHITE, OUTL, W, H, title, draw_char, comp, paste_c, ease_back, ease_out, clamp, text_sprite

NOTE = (196, 200, 186)
NOTE_D = (120, 130, 110)
_txt = {}
def label(txt, size=70, col=YEL):
    k = (txt, size, col)
    if k not in _txt: _txt[k] = text_sprite([(txt, col)], size, stroke=8)
    return _txt[k]

@E.sfx
def kaching():
    t = E.tarr(0.6)
    s = np.sin(E.osc(np.full_like(t, 2093))) + 0.6 * np.sin(E.osc(np.full_like(t, 2637)))
    return s * np.exp(-t * 7) * 0.35

@E.sfx
def flutter(dd=2.0):
    t = E.tarr(dd)
    n = np.random.default_rng(3).standard_normal(len(t))
    am = 0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 14 * t))
    return E.lp(n, 3) * am * np.minimum(1, t / 0.1) * np.minimum(1, (dd - t) / 0.3) * 0.25

def note(d, x, y, w=120, ang=0.0):
    h = w * 0.46
    ca, sa = math.cos(ang), math.sin(ang)
    pts = [(x + px * ca - py * sa, y + px * sa + py * ca) for px, py in ((-w/2, -h/2), (w/2, -h/2), (w/2, h/2), (-w/2, h/2))]
    d.polygon(pts, fill=NOTE, outline=OUTL)
    d.ellipse([x - h * 0.28, y - h * 0.28, x + h * 0.28, y + h * 0.28], outline=NOTE_D, width=3)

def note_rain(frame, d, T, sc):
    for k in range(14):
        ph = (T * 0.3 + k / 14) % 1.0
        x = (k * 157) % 1000 + 40 + 30 * math.sin(T * 2 + k)
        y = 380 + 950 * ph
        if (860 < y < 1300 and 330 < x < 750) or 1150 < y: continue
        note(d, x, y, 110, math.sin(T * 3 + k) * 0.6)

def deal_props(frame, d, T, sc):
    if T > 5.5:
        spr = label("1,00,00,00,00,000", 74)
        paste_c(frame, spr, 540, 1225, 0.3 + 0.7 * ease_back((T - 5.5) / 0.35))

def spent(T):
    cr = max(0.0, (T - 11.3)) * 1.16
    return f"SPENT: ₹{cr:,.1f} CRORE"

def coins(frame, d, T, sc):
    for k in range(10):
        ph = (T * 1.0 + k / 10) % 1.0
        x = 540 + (k - 4.5) * 90
        y = 1250 - 380 * ph
        a = 1 - ph
        if a > 0.1:
            note(d, x, y, 90 * (0.6 + 0.4 * a), ph * 3)

def flats(frame, d, T, sc):
    lt = T - 18.0
    for i in range(7):
        t0 = 0.6 + i * 0.7
        if lt < t0: continue
        p = ease_back((lt - t0) / 0.35)
        x = 80 + i * 155; hgt = (260 + (i * 73) % 160) * p
        d.rectangle([x, 1260 - hgt, x + 120, 1260], fill=(230, 200, 160), outline=OUTL, width=5)
        for r in range(int(hgt // 55)):
            for c in range(2):
                wx = x + 20 + c * 50; wy = 1260 - hgt + 18 + r * 55
                if wy + 30 < 1255:
                    d.rectangle([wx, wy, wx + 30, wy + 30], fill=(120, 190, 240), outline=OUTL, width=3)

def moon_props(frame, d, T, sc):
    spr = draw_char("moon", 260, T, 0, E.blink_at(T, 0.1), (-0.4, 0.3), 1)
    comp(frame, spr, 800 - 130, 450 - 130 + 600)
    spr = label("x 160", 90)
    comp(frame, spr, 800 - spr.width / 2, 815)

def rocket_pos(T):
    lt = T - 25.0
    return (330 + 30 * math.sin(lt * 2), 960 - 30 * math.sin(lt * 3), 400)

def zzz(frame, d, T, sc):
    for k in range(3):
        ph = (T * 0.5 + k / 3) % 1.0
        spr = label("Z", int(50 + 40 * ph), WHITE)
        comp(frame, spr, 760 + 90 * ph, 780 + 0 - 200 * ph + 300)
    spr = label("16 waking hours", 60)
    comp(frame, spr, 540 - spr.width / 2, 1195)

def pile(frame, d, T, sc):
    lt = T - 39.0
    for r in range(6):
        for c in range(5 - r % 2):
            note(d, 250 + c * 140 + (70 if r % 2 else 0), 1290 - r * 30, 150)
    # one note flipping from the pile to the side
    ph = (lt * 1.0) % 1.0
    note(d, 300 + 500 * ph, 1100 - 160 * math.sin(math.pi * ph), 130, ph * math.pi * 2)

def stack(frame, d, T, sc):
    lt = T - 46.0
    p = ease_out(clamp((lt - 0.3) / 3.0))
    top = 1320 - 940 * p
    d.rectangle([450, top, 630, 1320], fill=NOTE, outline=OUTL, width=6)
    for y in range(int(top) + 14, 1320, 22):
        d.line([(456, y), (624, y)], fill=NOTE_D, width=2)
    d.rectangle([0, 1320, W, 1340], fill=(80, 160, 90))
    ym = 1320 - 470
    if p > 0.5:
        for x in range(30, 1050, 50):
            d.line([(x, ym), (x + 28, ym)], fill=(255, 120, 120), width=6)
        spr = label("EDGE OF SPACE: 100 km", 48, WHITE)
        comp(frame, spr, 540 - spr.width / 2, ym + 14)
    if p > 0.97:
        spr = label("~200 km", 64)
        comp(frame, spr, 660, top - 10)

def twist_props(frame, d, T, sc):
    lt = T - 53.0
    if lt > 2.0:
        note(d, 540, 1235, 200, 0.05 * math.sin(T * 3))
        spr = label("~₹685", 72)
        paste_c(frame, spr, 540, 1235, 0.3 + 0.7 * ease_back((lt - 2.0) / 0.35))

S = [
    dict(id="intro", s=0.0, e=4.0),
    dict(id="deal", s=4.0, e=11.0, bg="living", clock="24 HOURS LEFT", char="kid", pos=(540, 1060, 480),
         props=note_rain, props_after=deal_props, look=(0, -0.3),
         narr="₹1 LAKH CRORE is a 1 with 12 ZEROS. Spend it all in a day.", n_at=4.2,
         say="Easy! I LOVE shopping.", say_at=7.6, pitch=600),
    dict(id="rate", s=11.0, e=18.0, bg="office", clock=spent, char="kid", pos=(540, 960, 480),
         props_after=coins, look=(0, -0.4),
         narr="A day has 86,400 SECONDS. That's ₹1.16 CRORE every second!", n_at=11.2,
         say="Every SECOND?!", say_at=15.0, pitch=640),
    dict(id="flats", s=18.0, e=25.0, bg="day", clock="₹1 CRORE A FLAT", char="kid", pos=(540, 1020, 420),
         props=flats, look=(0.3, -0.3),
         narr="Buy a ₹1 crore flat EVERY second, and you're STILL behind.", n_at=18.2,
         say="Where do I even SIGN?", say_at=21.6, pitch=600),
    dict(id="moon", s=25.0, e=32.0, bg="space", clock="₹615 CRORE EACH", char="rocket", pos=rocket_pos,
         props=moon_props, look=(0.5, -0.3),
         narr="Chandrayaan-3 cost about ₹615 crore. That's about 160 MOON missions!", n_at=25.2,
         say="Moon trips for EVERYONE!", say_at=28.6, pitch=520),
    dict(id="sleep", s=32.0, e=39.0, bg="bedroom", clock="SLEEP 8 HOURS?", char="kid", state="puff",
         pos=(470, 1020, 460), props=zzz, look=(0, 0.2),
         narr="Sleep 8 hours, and it's ₹1.74 CRORE every waking second.", n_at=32.2,
         say="Fine. NO sleep.", say_at=35.6, pitch=600),
    dict(id="count", s=39.0, e=46.0, bg="night", clock="200 CRORE NOTES", char="uncle", pos=(540, 960, 460),
         props=pile, look=(0, 0.3),
         narr="In ₹500 notes, that's 200 CRORE notes. Counting one a second? 63 YEARS.", n_at=39.2,
         say="My hand HURTS.", say_at=42.8, pitch=300),
    dict(id="stack", s=46.0, e=53.0, bg="space", clock="STACK THEM UP",
         props=stack,
         narr="At about 0.1 mm a note, the pile is ~200 KM tall. Past SPACE!", n_at=46.2),
    dict(id="twist", s=53.0, e=60.0, bg="diwali", clock="SHARE IT?", char="kid", pos=(540, 900, 420),
         twist=True, props_after=twist_props, look=(0, 0.3),
         narr="Twist: split it among all 146 crore Indians, and you get ~₹685 EACH.", n_at=53.2,
         say="That's IT?!", say_at=56.8, pitch=600),
    dict(id="outro", s=60.0, e=65.0),
]

def intro_extra(frame, d, T):
    if T >= 1.9:
        for k in range(5):
            note(d, 220 + k * 160, 1330 + 25 * math.sin(T * 4 + k), 120, 0.3 * math.sin(T * 3 + k))

cfg = dict(
    total=65.0, scenes=S,
    intro=dict(lines=[
        (title([("WHAT IF", YEL)], 220), 520, 0.2, "pop"),
        (title([("YOU GOT", WHITE)], 130), 720, 0.75, "right"),
        (title([("₹1 LAKH CRORE", YEL)], 120), 870, 1.05, "left"),
        (title([("...TO SPEND IN ", WHITE), ("1 DAY?", YEL)], 84), 1020, 1.5, "pop"),
    ], extra=intro_extra),
    outro=dict(lines=[(title([("What would ", WHITE), ("YOU", YEL)], 100), 470, 0.15),
                      (title([("buy first?", YEL)], 116), 600, 0.45)],
               row=[("kid", 1), ("uncle", "crown"), ("rocket", 1), ("moon", 1), ("samosa", 1)]),
    music=[dict(t0=0.2, t1=4.0, drums=False), dict(t0=4.0, t1=32.0), dict(t0=32.0, t1=39.0, drums=False, minor=True),
           dict(t0=39.0, t1=52.85, melody=True), dict(t0=60.0, t1=65.0, melody=True)],
    fx=[("kaching", 2.0, 0.8), ("flutter", 4.3, 0.6, dict(dd=3.0)), ("kaching", 5.6, 0.7),
        ("kaching", 11.6, 0.6), ("kaching", 12.6, 0.6), ("kaching", 13.6, 0.6), ("kaching", 14.6, 0.6),
        ("pop", 18.6, 0.5), ("pop", 19.3, 0.5), ("pop", 20.0, 0.5), ("pop", 20.7, 0.5), ("pop", 21.4, 0.5),
        ("rumble", 25.2, 0.6, dict(dd=3.0)), ("flutter", 39.4, 0.5, dict(dd=4.0)),
        ("whoosh", 46.4, 0.6, dict(dd=2.5)), ("kaching", 55.2, 0.6)],
)

if __name__ == "__main__":
    E.main(cfg, "what_if_you_had_to_spend_1_lakh_crore_in_a_day")
