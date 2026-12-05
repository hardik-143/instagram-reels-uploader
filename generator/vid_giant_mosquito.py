#!/usr/bin/env python3
"""What if a mosquito was as big as a dog? Square-cube law."""
import math
import numpy as np
from PIL import Image, ImageDraw
import engine as E
from engine import YEL, WHITE, OUTL, W, H, title, draw_char, comp, paste_c, ease_back, ease_out, clamp, text_sprite

RED = (200, 30, 45)
_txt = {}
def label(txt, size=70, col=YEL):
    k = (txt, size, col)
    if k not in _txt: _txt[k] = text_sprite([(txt, col)], size, stroke=8)
    return _txt[k]

@E.sfx
def buzz(dd=2.5, f0=560):
    t = E.tarr(dd); f = f0 + 40 * np.sin(2 * np.pi * 3 * t)
    s = np.sign(np.sin(E.osc(f))) * 0.25 + np.sin(E.osc(f * 2)) * 0.1
    return E.lp(s, 4) * np.minimum(1, t / 0.2) * np.minimum(1, (dd - t) / 0.4) * 0.35

@E.sfx
def creak(dd=1.2):
    t = E.tarr(dd); f = 90 + 30 * np.sin(2 * np.pi * 7 * t)
    s = np.sign(np.sin(E.osc(f))) * 0.3
    return E.lp(s, 6) * np.minimum(1, t / 0.05) * np.minimum(1, (dd - t) / 0.3) * 0.5

# ---------- props ----------
def ruler(frame, d, T, sc, x0=160, x1=920, y=1120):
    d.rounded_rectangle([x0, y, x1, y + 56], radius=8, fill=(250, 215, 90), outline=OUTL, width=5)
    for k in range(0, 31):
        x = x0 + 20 + k * (x1 - x0 - 40) / 30
        h = 26 if k % 5 == 0 else 14
        d.line([(x, y), (x, y + h)], fill=OUTL, width=3)

def tiny_props(frame, d, T, sc):
    ruler(frame, d, T, sc)
    spr = label("~0.5 cm", 62)
    comp(frame, spr, 540 - spr.width / 2, 1195)

def grow_k(T, sc=None):
    return ease_out(clamp((T - 12.0) / 3.0))

def grow_pos(T):
    k = grow_k(T)
    return (620, 1090 - 60 * k, int(200 + 400 * k))

def grow_props(frame, d, T, sc):
    spr = draw_char("dog", 380, T, 0, E.blink_at(T, 0.3), (0.6, -0.2), 1)
    comp(frame, spr, 200 - 190, 1150 - 190)
    k = grow_k(T)
    if k > 0.05:
        spr = label(f"{int(1 + 99 * k)}x", 90)
        comp(frame, spr, 900 - spr.width / 2, 1170)

def scale_props(frame, d, T, sc):
    # weighing scale under the mosquito
    d.rounded_rectangle([290, 1170, 790, 1250], radius=18, fill=(200, 205, 215), outline=OUTL, width=6)
    d.rounded_rectangle([430, 1182, 650, 1238], radius=10, fill=(30, 40, 50), outline=OUTL, width=4)
    p = ease_out(clamp((T - 19.5) / 2.5))
    kg = 0.000002 + p * 2.0
    txt = f"{kg:.1f} kg" if p > 0.02 else "0.000002 kg"
    spr = label(txt, 46, (120, 255, 140))
    comp(frame, spr, 540 - spr.width / 2, 1186)

def leg_rot(T):
    return 4 * math.sin(T * 9) if T > 27.5 else 0

def leg_props(frame, d, T, sc):
    for i, (txt, y) in enumerate((("Weight x1,000,000", 1150), ("Leg strength x10,000", 1218))):
        if T > 26.5 + i * 1.0:
            spr = label(txt, 50, YEL if i == 0 else WHITE)
            comp(frame, spr, 540 - spr.width / 2, y)

def leg_pos(T):
    sag = 40 * ease_out(clamp((T - 27.5) / 1.0))
    return (540, 900 + sag, 600)

def air_props(frame, d, T, sc):
    # little puffs of air struggling toward the body
    for k in range(8):
        ph = (T * 0.25 + k / 8) % 1.0
        side = -1 if k % 2 else 1
        x = 540 + side * (470 - 200 * ph)
        y = 900 + (k % 4) * 90 + 10 * math.sin(T * 3 + k)
        r = 22 * (1 - ph) + 6
        d.ellipse([x - r, y - r, x + r, y + r], outline=(200, 230, 255), width=5)

def fly_pos(T):
    lt = T - 39.0
    dip = 80 * abs(math.sin(lt * 1.6))
    return (540, 900 + dip, 560)

def fly_props(frame, d, T, sc):
    for k in range(5):
        x = 260 + k * 140
        y = 1110 + 12 * math.sin(T * 5 + k)
        d.line([(x, y), (x, y + 50)], fill=WHITE, width=6)
    spr = label("x100 load per wing", 52, YEL)
    comp(frame, spr, 540 - spr.width / 2, 1190)

def griffinfly(frame, d, T, sc):
    lt = T - 46.0
    cx = 540 + 60 * math.sin(lt * 0.8); cy = 960 + 20 * math.sin(lt * 2.0)
    fl = 14 * math.sin(T * 30)
    wc = (215, 235, 255, 255)
    for side in (-1, 1):
        for j, dy in enumerate((-30, 30)):
            wing = Image.new("RGBA", (340, 90), (0, 0, 0, 0))
            ImageDraw.Draw(wing).ellipse([4, 4, 336, 86], fill=wc, outline=OUTL, width=5)
            ang = side * (8 if j == 0 else -8) + (fl * 0.6 if j == 0 else -fl * 0.6) * side
            wing = wing.rotate(ang, resample=Image.BICUBIC, expand=True)
            wx = cx + side * 185 - wing.width / 2
            comp(frame, wing, wx, cy + dy - wing.height / 2)
    d = ImageDraw.Draw(frame)
    d.rounded_rectangle([cx - 22, cy - 70, cx + 22, cy + 200], radius=20, fill=(60, 140, 120), outline=OUTL, width=5)
    d.ellipse([cx - 40, cy - 120, cx + 40, cy - 50], fill=(70, 170, 140), outline=OUTL, width=5)
    d.ellipse([cx - 30, cy - 105, cx - 6, cy - 80], fill=WHITE, outline=OUTL, width=3)
    d.ellipse([cx + 6, cy - 105, cx + 30, cy - 80], fill=WHITE, outline=OUTL, width=3)
    spr = label("70 cm wings", 56, YEL)
    comp(frame, spr, 540 - spr.width / 2, 680)

def bottles(frame, d, T, sc):
    lt = T - 53.0
    for i in range(5):
        x = 175 + i * 182; y0, y1 = 1030, 1190
        d.rounded_rectangle([x - 52, y0, x + 52, y1], radius=18, fill=(235, 240, 248), outline=OUTL, width=6)
        d.rectangle([x - 22, y0 - 40, x + 22, y0], fill=(235, 240, 248), outline=OUTL, width=6)
        fill = clamp((lt - 1.5 - i * 0.45) / 0.6)
        if fill > 0:
            top = y1 - 8 - (y1 - y0 - 16) * fill
            d.rounded_rectangle([x - 44, top, x + 44, y1 - 8], radius=12, fill=RED)
        spr = label("1 L", 44, WHITE)
        comp(frame, spr, x - spr.width / 2, y1 + 6)

S = [
    dict(id="intro", s=0.0, e=4.0),
    dict(id="tiny", s=4.0, e=11.0, bg="night", clock="2 MILLIGRAMS", char="mosquito", pos=(540, 940, 360),
         props=tiny_props, look=(0.2, 0.1),
         narr="A real mosquito: about HALF a centimetre long, just 2 MILLIGRAMS.", n_at=4.2,
         say="Tiny... but SO annoying.", say_at=7.0, pitch=700),
    dict(id="grow", s=11.0, e=18.0, bg="day", clock="100x LONGER", char="mosquito", pos=grow_pos,
         props=grow_props, look=(-0.5, 0.1),
         narr="Now stretch it 100 TIMES longer. Half a metre, as big as a DOG.", n_at=11.2,
         say="Who's TINY now?", say_at=15.4, pitch=560),
    dict(id="weight", s=18.0, e=25.0, bg="day", clock="1,000,000x HEAVIER", char="mosquito", pos=(540, 950, 600),
         props=scale_props, look=(0, 0.4),
         narr="But its weight jumps a MILLION times, to about 2 KILOGRAMS.", n_at=18.2,
         say="Oof. I feel HEAVY.", say_at=22.2, pitch=520),
    dict(id="legs", s=25.0, e=32.0, bg="night", clock="SQUARE-CUBE LAW", char="mosquito", pos=leg_pos, rot=leg_rot,
         props=leg_props, look=(0, 0.5),
         narr="Its thin legs get only 10,000x STRONGER. They'd BUCKLE.", n_at=25.2,
         say="My KNEES! Wait...", say_at=28.6, pitch=520),
    dict(id="air", s=32.0, e=39.0, bg="night", clock="NO LUNGS", char="mosquito", pos=(540, 1000, 600),
         props=air_props, look=(0, 0),
         narr="No LUNGS, just tiny air TUBES. Many scientists think that keeps insects SMALL.", n_at=32.2,
         say="Can't... catch... BREATH!", say_at=35.6, pitch=480),
    dict(id="fly", s=39.0, e=46.0, bg="day", clock="TOO HEAVY TO FLY", char="mosquito", pos=fly_pos,
         props=fly_props, look=(0, -0.4),
         narr="Each wing carries 100x more weight. Hovering? FORGET it.", n_at=39.2,
         say="Flap harder! FLAP!", say_at=42.6, pitch=600),
    dict(id="ancient", s=46.0, e=53.0, bg="cretaceous", clock="300 MILLION YEARS AGO",
         props=griffinfly,
         narr="Air was about 35% OXYGEN then. Griffinflies had 70 CM wings!", n_at=46.2),
    dict(id="twist", s=53.0, e=60.0, bg="night", clock="ONE BITE", char="mosquito", state="wink",
         pos=(540, 880, 340), twist=True, props=bottles, look=(0, 0.3),
         narr="Twist: they drink 2-3x their WEIGHT. That's 4-6 LITRES, ALL your blood!", n_at=53.2,
         say="Just a small SIP?", say_at=56.6, pitch=600, bubble_y=700),
    dict(id="outro", s=60.0, e=65.0),
]

def intro_extra(frame, d, T):
    if T >= 1.9:
        x = 540 + 60 * math.sin(T * 4); y = 1400 + 30 * math.sin(T * 7)
        paste_c(frame, draw_char("mosquito", 360, T, 0, False, (0, 0), 1), x, y, ease_back((T - 1.9) / 0.4))

cfg = dict(
    total=65.0, scenes=S,
    intro=dict(lines=[
        (title([("WHAT IF", YEL)], 220), 560, 0.2, "pop"),
        (title([("A MOSQUITO", WHITE)], 130), 770, 0.75, "right"),
        (title([("WAS AS BIG", WHITE)], 130), 915, 1.05, "left"),
        (title([("AS A ", WHITE), ("DOG?", YEL)], 120), 1060, 1.5, "pop"),
    ], extra=intro_extra),
    outro=dict(lines=[(title([("Would ", WHITE), ("YOU", YEL), (" still", WHITE)], 100), 470, 0.15),
                      (title([("swat it?", YEL)], 116), 600, 0.45)],
               row=[("mosquito", 1), ("dog", 1), ("kid", 1), ("heart", 1), ("earth", 1)],
               note=text_sprite([("Real bites take only a tiny drop!", WHITE)], 44, stroke=6)),
    music=[dict(t0=0.2, t1=4.0, drums=False), dict(t0=4.0, t1=32.0), dict(t0=32.0, t1=39.0, drums=False, minor=True),
           dict(t0=39.0, t1=52.85, melody=True), dict(t0=60.0, t1=65.0, melody=True)],
    fx=[("buzz", 2.0, 0.8, dict(dd=2.0)), ("buzz", 4.3, 0.7, dict(dd=2.5)),
        ("buzz", 12.0, 0.7, dict(dd=3.5, f0=300)), ("buzz", 15.0, 0.6, dict(dd=2.0, f0=160)),
        ("rumble", 19.5, 0.5, dict(dd=2.5)), ("creak", 27.4, 0.9), ("crash", 28.2, 0.4),
        ("gasp", 33.0, 0.6), ("gasp", 35.0, 0.6), ("wind", 39.0, 0.4, dict(dd=7.0)),
        ("buzz", 46.3, 0.5, dict(dd=5.0, f0=120)),
        ("bubbles", 54.6, 0.5, dict(dd=3.0))],
)

if __name__ == "__main__":
    E.main(cfg, "what_if_a_mosquito_was_as_big_as_a_dog")
