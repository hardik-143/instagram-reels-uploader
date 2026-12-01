#!/usr/bin/env python3
"""What if you poked the Moon with a giant stick? Facts: mean Earth-Moon distance ~384,400 km (NASA / RMG); a push
travels along a rod as a compression wave at the speed of sound in the material, not instantly and not at light
speed (IFLScience 2025, on Brian Haidet's AlphaPhoenix experiment); extensional (thin-rod) sound speed in steel
~5,000-5,180 m/s (Engineering ToolBox; HyperPhysics / CRC Handbook) -> ~5 km/s, ~18,000 km/h; 384,400 km / 5 km/s =
~76,900 s = ~21 h; light: 384,400 / 299,792 = ~1.3 s. A 1 m thick steel rod (7,900 kg/m3): pi/4 * 384.4e6 m3 * 7.9 t
= ~2.4 billion tonnes; India's crude steel output FY2025-26 was 168.4 Mt (Ministry of Steel, via Tribune/Lokmat)
-> ~14 years. Moon orbits at ~3,683 km/h (Caltech IPAC Cool Cosmos). Twist: Apollo 11's laser retroreflector
(20 Jul 1969, 100 corner cubes) still reflects lasers; round trip ~2.5 s; distance now measured to ~1 mm (NIST)."""
import math
from PIL import Image, ImageDraw
import engine as E
from engine import YEL, WHITE, OUTL, W, H, title, draw_char, comp, paste_c, ease_back, ease_out, clamp, text_sprite

TW = 53.0
STEEL = (165, 172, 188)
RED = (235, 70, 60)

_txt = {}
def label(txt, size=56, col=WHITE):
    k = (txt, size, col)
    if k not in _txt: _txt[k] = text_sprite([(txt, col)], size, stroke=8)
    return _txt[k]

def top_label(frame, txt, y=400, col=YEL, size=68):
    l = label(txt, size, col)
    comp(frame, l, 540 - l.width / 2, y)

def lab_at(frame, txt, x, y, col=WHITE, size=52):
    l = label(txt, size, col); comp(frame, l, x - l.width / 2, y - l.height / 2)

def mini(frame, kind, x, y, size, T, state=1, look=(0, 0.2), talk=0.0):
    size = max(2, int(size))
    spr = draw_char(kind, size, T, talk, False, look, state)
    comp(frame, spr, x - size / 2, y - size / 2)

def moon_disc(d, x, y, r):
    d.ellipse([x - r, y - r, x + r, y + r], fill=(222, 222, 230), outline=OUTL, width=max(3, int(r / 25)))
    for fx, fy, fr in ((-0.4, -0.35, 0.2), (0.3, 0.3, 0.24), (0.35, -0.4, 0.12), (-0.35, 0.35, 0.13)):
        d.ellipse([x + fx * r - fr * r, y + fy * r - fr * r, x + fx * r + fr * r, y + fy * r + fr * r],
                  fill=(192, 192, 206))

def earth(frame, x, y, size, T, spin=0):
    e = draw_char("earth", size, T, 0, False, (0.3, -0.2), spin)
    paste_c(frame, e, x, y, 1)

EX, EY, MX, MY = 200, 1150, 860, 880

def stick(d, x0, y0, x1, y1, frac=1.0, w=14):
    xe, ye = x0 + (x1 - x0) * frac, y0 + (y1 - y0) * frac
    d.line([(x0, y0), (xe, ye)], fill=OUTL, width=w + 8)
    d.line([(x0, y0), (xe, ye)], fill=STEEL, width=w)
    return xe, ye

# ---------------------------------------------------------------- props
def build_props(frame, d, T, sc):
    lt = T - sc["s"]
    earth(frame, EX, EY, 260, T)
    moon_disc(d, MX, MY, 90)
    f = ease_out(clamp((lt - 0.4) / 3.0))
    stick(d, EX + 90, EY - 60, MX - 70, MY + 40, f)
    if lt > 3.6: lab_at(frame, "384,400 KM", 540, 1260, YEL, 64)

def weight_props(frame, d, T, sc):
    lt = T - sc["s"]
    n = min(14, int(max(0, lt - 0.5) / 0.22) + 1)
    for k in range(n):
        y = 1240 - k * 34
        d.rounded_rectangle([300, y - 26, 780, y], radius=6, fill=STEEL, outline=OUTL, width=5)
    if lt > 3.8:
        lab_at(frame, "= 14 YEARS", 540, 590, YEL, 80)
        lab_at(frame, "OF INDIA'S STEEL", 540, 680, WHITE, 56)
    lab_at(frame, "1 M THICK", 540, 1300, WHITE, 48)

def push_props(frame, d, T, sc):
    lt = T - sc["s"]
    push = 18 * ease_out(clamp((lt - 1.5) / 0.4)) if lt < 4.5 else 18
    moon_disc(d, MX, MY - 40, 90)
    stick(d, 330 + push, 1060, MX - 70, MY)
    mini(frame, "kid", 230 + push, 1080, 300, T, 1, (0.6, -0.3))
    if lt > 2.0: lab_at(frame, "PUSH!", 260, 860, YEL, 70)
    if lt > 3.4: lab_at(frame, "INSTANT POKE?", 640, 700, WHITE, 64)

def wave_props(frame, d, T, sc):
    lt = T - sc["s"]
    n = 9
    pos = (lt - 1.0) * 1.6  # pulse position in atom units
    for k in range(n):
        x = 140 + k * 100
        sh = 0
        if lt > 1.0:
            sh = 28 * math.exp(-((k - pos) ** 2) / 0.6)
        cx = x + sh
        if k < n - 1:
            d.line([(cx + 30, 1080), (140 + (k + 1) * 100 + 28 * math.exp(-((k + 1 - pos) ** 2) / 0.6) - 30, 1080)]
                   if lt > 1.0 else [(cx + 30, 1080), (x + 70, 1080)], fill=STEEL, width=8)
        col = YEL if sh > 10 else (190, 200, 220)
        d.ellipse([cx - 32, 1048, cx + 32, 1112], fill=col, outline=OUTL, width=5)
    lab_at(frame, "ATOMS IN STEEL", 540, 1220, WHITE, 52)
    if lt > 2.0: top_label(frame, "NUDGE... NUDGE... NUDGE", 680, YEL, 60)

def speed_props(frame, d, T, sc):
    lt = T - sc["s"]
    lab_at(frame, "5 KM/S", 540, 760, YEL, 130)
    if lt > 1.6: lab_at(frame, "= 18,000 KM/H", 540, 900, WHITE, 70)
    if lt > 3.4:
        lab_at(frame, "~15x FASTER THAN", 540, 1080, WHITE, 52)
        lab_at(frame, "SOUND IN AIR", 540, 1150, YEL, 60)

def time_props(frame, d, T, sc):
    lt = T - sc["s"]
    earth(frame, EX, EY, 240, T)
    moon_disc(d, MX, MY, 90)
    x0, y0, x1, y1 = EX + 90, EY - 60, MX - 70, MY + 40
    stick(d, x0, y0, x1, y1)
    lp = clamp((lt - 0.5) / 0.6)
    if 0.5 < lt < 1.4:
        lx, ly = x0 + (x1 - x0) * lp, y0 + (y1 - y0) * lp
        d.ellipse([lx - 16, ly - 16, lx + 16, ly + 16], fill=WHITE, outline=OUTL, width=4)
    if lt > 1.2: lab_at(frame, "LIGHT: 1.3 S", 300, 700, WHITE, 52)
    p = clamp((lt - 1.5) / 4.8)
    px, py = x0 + (x1 - x0) * p, y0 + (y1 - y0) * p
    r = 24 + 6 * math.sin(T * 12)
    d.ellipse([px - r, py - r, px + r, py + r], fill=YEL, outline=OUTL, width=5)
    if lt > 1.5: lab_at(frame, "PUSH: %d H" % int(round(21 * p)), 560, 1290, YEL, 60)

def time_clock(T):
    sc_s = 39.0
    p = clamp((T - sc_s - 1.5) / 4.8)
    return "%d HOURS" % int(round(21 * p))

def snap_props(frame, d, T, sc):
    lt = T - sc["s"]
    earth(frame, EX, EY, 240, T, spin=lt * 0.4)
    mx = MX - 60 * ease_out(clamp(lt / 5.0))
    my = MY - 120 * ease_out(clamp(lt / 5.0))
    moon_disc(d, mx, my, 90)
    x0, y0 = EX + 90, EY - 60
    x1, y1 = mx - 70, my + 40
    bend = 160 * ease_out(clamp((lt - 0.6) / 2.8))
    broken = lt > 3.6
    pts = []
    for k in range(21):
        u = k / 20
        x = x0 + (x1 - x0) * u + bend * math.sin(math.pi * u) * 0.5
        y = y0 + (y1 - y0) * u + bend * math.sin(math.pi * u)
        pts.append((x, y))
    if broken:
        a, b = pts[:9], pts[12:]
        drop = 40 * ease_out(clamp((lt - 3.6) / 0.8))
        a = [(x, y + drop * (i / 8)) for i, (x, y) in enumerate(a)]
        for seg in (a, b):
            d.line(seg, fill=OUTL, width=22, joint="curve"); d.line(seg, fill=STEEL, width=14, joint="curve")
        lab_at(frame, "SNAP!", 520, 1120, RED, 90)
    else:
        d.line(pts, fill=OUTL, width=22, joint="curve"); d.line(pts, fill=STEEL, width=14, joint="curve")
    if lt > 0.8: lab_at(frame, "MOON: 3,683 KM/H", 540, 1300, YEL, 56)

def twist_props(frame, d, T, sc):
    lt = T - sc["s"]
    moon_disc(d, 760, 780, 170)
    d.rectangle([690, 840, 770, 880], fill=(120, 140, 170), outline=OUTL, width=4)
    for k in range(4):
        d.rectangle([696 + k * 18, 846, 708 + k * 18, 874], fill=(200, 220, 255))
    earth(frame, 220, 1200, 220, T)
    if lt > 0.8:
        u = (lt - 0.8) % 2.5 / 2.5
        if u < 0.5:
            p = u / 0.5; a, b = (300, 1130), (730, 860)
        else:
            p = (u - 0.5) / 0.5; a, b = (730, 860), (300, 1130)
        hx, hy = a[0] + (b[0] - a[0]) * p, a[1] + (b[1] - a[1]) * p
        d.line([(300, 1130), (730, 860)], fill=(255, 80, 80, 90), width=4)
        d.ellipse([hx - 14, hy - 14, hx + 14, hy + 14], fill=(255, 90, 90), outline=OUTL, width=3)
    if lt > 1.5: lab_at(frame, "APOLLO 11 MIRROR", 640, 1040, WHITE, 50)
    if lt > 3.0: lab_at(frame, "BACK IN 2.5 S", 540, 1310, YEL, 64)

S = [
    dict(id="intro", s=0.0, e=4.0),
    dict(id="build", s=4.0, e=11.0, bg="space", clock="384,400 KM", props=build_props,
         narr="You build a STEEL stick from India all the way to the MOON.", n_at=4.2, narr_y=1530),
    dict(id="weight", s=11.0, e=18.0, bg="night", clock="2.4 BILLION TONNES", props=weight_props,
         narr="Just 1 METRE thick, it weighs about 2.4 BILLION TONNES.", n_at=11.2, narr_y=1530),
    dict(id="push", s=18.0, e=25.0, bg="space", clock="GIVE IT A PUSH", props=push_props,
         narr="You push your end. Does the Moon get poked INSTANTLY?", n_at=18.2, narr_y=1530),
    dict(id="wave", s=25.0, e=32.0, bg="night", clock="NOPE", props=wave_props,
         narr="No! Each ATOM nudges the next, so your push travels at the SPEED OF SOUND in steel.",
         n_at=25.2, narr_y=1530),
    dict(id="speed", s=32.0, e=39.0, bg="speed", clock="SOUND IN STEEL", props=speed_props,
         narr="That's about 5 KM every second. Fast... but space is HUGE.", n_at=32.2, narr_y=1530),
    dict(id="time", s=39.0, e=46.0, bg="space", clock=time_clock, props=time_props,
         narr="Your poke reaches the Moon after about 21 HOURS. Light takes 1.3 SECONDS.", n_at=39.2,
         narr_y=1530),
    dict(id="snap", s=46.0, e=TW, bg="space", clock="MEANWHILE...", props=snap_props,
         narr="But Earth SPINS and the Moon races along its orbit. Your stick BENDS and SNAPS!", n_at=46.2,
         narr_y=1530),
    dict(id="twist", s=TW, e=60.0, bg="twist", clock="PLOT TWIST", twist=True, props=twist_props,
         narr="Twist: we DO poke the Moon, with LASERS off Apollo 11's MIRROR!", n_at=TW + 0.2,
         narr_y=1530),
    dict(id="outro", s=60.0, e=65.0),
]

def intro_extra(frame, d, T):
    if T >= 1.6:
        p = min(ease_back((T - 1.6) / 0.5), 1.15)
        mini(frame, "kid", 300, 1260, 260 * p + 2, T, 1, (0.6, -0.3))
        moon_disc(d, 820, 1150, 90 * p + 1)
        if T > 2.0:
            f = ease_out(clamp((T - 2.0) / 1.2))
            stick(d, 400, 1250, 750, 1190, f)

cfg = dict(
    total=65.0, scenes=S,
    intro=dict(lines=[
        (title([("WHAT IF", YEL)], 220), 480, 0.2, "pop"),
        (title([("YOU POKED", WHITE)], 130), 690, 0.75, "right"),
        (title([("THE MOON?", YEL)], 130), 830, 1.05, "left"),
    ], extra=intro_extra),
    outro=dict(lines=[(title([("What would ", WHITE), ("YOU", YEL)], 96), 470, 0.15),
                      (title([("poke with it?", WHITE)], 96), 600, 0.45)],
               row=[("kid", 1), ("moon", 1), ("earth", 0), ("uncle", 1), ("kid", "puff")]),
    music=[dict(t0=0.2, t1=4.0, drums=False), dict(t0=4.0, t1=25.0, melody=True),
           dict(t0=25.0, t1=39.0), dict(t0=39.0, t1=TW - 0.15, melody=True, minor=True),
           dict(t0=TW + 2.0, t1=65.0, melody=True)],
    drones=[dict(t0=TW, dur=7.0, g=0.12)],
    fx=[("whoosh", 4.6, 0.25), ("boom", 14.6, 0.3), ("click", 19.6, 0.3), ("tick", 26.5, 0.15),
        ("tick", 27.2, 0.15), ("tick", 27.9, 0.15), ("whoosh", 33.0, 0.25), ("ding", 40.0, 0.2),
        ("ding", 45.2, 0.2), ("crash", 49.7, 0.35), ("pop", TW + 1.0, 0.25)],
)

if __name__ == "__main__":
    E.main(cfg, "what_if_you_poked_the_moon")
