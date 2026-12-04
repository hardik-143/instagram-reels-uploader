#!/usr/bin/env python3
"""What if railway tracks had no stones? Facts: the stones are track ballast; it spreads axle loads from the sleepers
to the ground, holds sleepers against sideways and lengthwise movement, drains water, absorbs vibration and noise
(IIT Kanpur SATHEE railway track-engineering notes on ballast; Wikipedia 'Track ballast'). Angular broken stone
interlocks; rounded river gravel interlocks poorly (SATHEE). Axle load of 25 tonnes on DFCCIL's Western Dedicated
Freight Corridor (Indian Masterminds, Mar 2026). Rail steel expands ~11.5 x 10^-6 per degree C (BrainKart 'Theory of
Long Welded Rails'), so 1 km x 40 C = ~46 cm. Track buckling in continuous welded rail comes from heat-driven
compressive force plus weakened track; missing ballast on the crib/shoulder cuts lateral resistance (US DOT Volpe
'Track buckling research'). Twist: the Mumbai-Ahmedabad bullet train is getting the Japanese Shinkansen J-slab
ballastless track, a first for India (Free Press Journal quoting NHSRCL; NHSRCL press releases)."""
import math
import numpy as np
from PIL import Image, ImageDraw
import engine as E
from engine import YEL, WHITE, OUTL, W, H, title, comp, ease_back, ease_out, clamp, text_sprite
from make_reel import grad, paste_c

TW = 60.0
STONE = [(150, 150, 156), (124, 124, 132), (176, 172, 170), (108, 106, 112)]
SOIL, MUD = (170, 124, 80), (110, 78, 52)
SLEEPER = (196, 196, 200)
RAIL, RAIL_L = (96, 100, 112), (170, 176, 190)
GROUND_Y = 1340
RAIL_Y = 1110

_txt = {}
def label(txt, size=56, col=WHITE):
    k = (txt, size, col)
    if k not in _txt: _txt[k] = text_sprite([(txt, col)], size, stroke=8)
    return _txt[k]

def top_label(frame, txt, y=380, col=YEL, size=68):
    l = label(txt, size, col); comp(frame, l, 540 - l.width / 2, y)

def lab_at(frame, txt, x, y, col=WHITE, size=52):
    l = label(txt, size, col); comp(frame, l, x - l.width / 2, y - l.height / 2)

# ---------------------------------------------------------------- backgrounds
_bgc = {}
def scenery(kind="day"):
    if kind in _bgc: return _bgc[kind]
    sky = {"day": [(0, (110, 190, 240)), (0.6, (214, 236, 250)), (1, (214, 236, 250))],
           "rain": [(0, (70, 84, 104)), (0.6, (140, 150, 164)), (1, (140, 150, 164))],
           "hot": [(0, (255, 140, 70)), (0.6, (255, 206, 130)), (1, (255, 206, 130))]}[kind]
    img = grad(sky, W, H); d = ImageDraw.Draw(img)
    if kind == "hot":
        d.ellipse([820, 520, 1000, 700], fill=(255, 240, 170))
    hill = {"day": (120, 180, 110), "rain": (90, 120, 96), "hot": (200, 160, 90)}[kind]
    d.polygon([(0, 1150), (260, 1040), (520, 1120), (800, 1020), (1080, 1100), (1080, H), (0, H)], fill=hill)
    d.rectangle([0, GROUND_Y, W, H], fill=SOIL if kind != "rain" else MUD)
    _bgc[kind] = img
    return img

def plain(kind):
    if kind in _bgc: return _bgc[kind]
    cols = {"top": [(0, (196, 170, 120)), (1, (176, 150, 104))],
            "lab": [(0, (60, 70, 110)), (1, (30, 36, 70))]}[kind]
    img = grad(cols, W, H); _bgc[kind] = img
    return img

def bg_day(T): return scenery("day")
def bg_hot(T): return scenery("hot")
def bg_rain(T):
    img = scenery("rain").copy(); d = ImageDraw.Draw(img, "RGBA")
    for k in range(90):
        x = (k * 97 + T * 120) % (W + 100) - 50
        y = (k * 211 + T * 1400) % 1500 + 200
        d.line([(x, y), (x - 10, y + 40)], fill=(200, 220, 255, 170), width=4)
    return img
def bg_top(T): return plain("top")
def bg_lab(T): return plain("lab")

# ---------------------------------------------------------------- track drawing (side view)
_rng = np.random.default_rng(7)
STONES = [(_rng.uniform(-20, 1100), _rng.uniform(0, 1), _rng.uniform(14, 26), int(_rng.integers(0, 4)),
           _rng.uniform(0, 6.28)) for _ in range(420)]

def stone(d, x, y, r, col, a):
    pts = [(x + r * math.cos(a + k * 1.25) * (0.8 + 0.25 * (k % 2)), y + r * 0.75 * math.sin(a + k * 1.25))
           for k in range(5)]
    d.polygon(pts, fill=col, outline=(70, 70, 76))

def track(d, ballast=1.0, wav=0.0, T=0.0, mud=0.0):
    """ballast: 0..1 amount left; wav: sleeper sink amplitude in px."""
    top = 1190
    if ballast > 0.01:
        h = (GROUND_Y - top) * ballast
        d.polygon([(-20, GROUND_Y), (-20, GROUND_Y - h), (1100, GROUND_Y - h), (1100, GROUND_Y)], fill=(128, 128, 134))
        for (x, f, r, c, a) in STONES:
            y = GROUND_Y - f * h
            if f * h > 2: stone(d, x, y, r, STONE[c], a)
    if mud > 0:
        for k, x in enumerate((140, 470, 820)):
            w = 120 + 40 * mud
            d.ellipse([x - w, GROUND_Y - 18, x + w, GROUND_Y + 22], fill=(90, 140, 200))
    # sleepers
    xs = list(range(-40, 1120, 120))
    def sink(x): return wav * (0.5 + 0.5 * math.sin(x / 150.0 + 1.3)) if wav else 0.0
    base = 1150 if ballast > 0.5 else GROUND_Y - 40
    for x in xs:
        y = base + sink(x)
        d.rectangle([x - 34, y, x + 34, y + 40], fill=SLEEPER, outline=OUTL, width=4)
    # rail follows sleepers
    pts_top = [(x, base - 32 + sink(x)) for x in range(-40, 1121, 20)]
    pts_bot = [(x, base + sink(x)) for x in range(1120, -41, -20)]
    d.polygon(pts_top + pts_bot, fill=RAIL, outline=OUTL)
    d.line([(x, y + 6) for x, y in pts_top], fill=RAIL_L, width=6)

def train_y(ballast, wav, x=540):
    base = 1150 if ballast > 0.5 else GROUND_Y - 40
    s = wav * (0.5 + 0.5 * math.sin(x / 150.0 + 1.3)) if wav else 0.0
    return base - 32 + s - 175

TRN = 360

# ---------------------------------------------------------------- props
def look_props(frame, d, T, sc):
    lt = T - sc["s"]
    track(d, 1.0)
    if lt > 0.6: top_label(frame, "LOOK DOWN!", 400, YEL, 90)
    if lt > 2.6:
        lab_at(frame, "BALLAST", 760, 600, YEL, 80)
        d.line([(760, 650), (700, 1220)], fill=WHITE, width=9)
        d.ellipse([686, 1206, 714, 1234], fill=WHITE, outline=OUTL, width=4)
    if lt > 4.0: lab_at(frame, "SLEEPERS", 260, 640, WHITE, 64)

def gone_props(frame, d, T, sc):
    lt = T - sc["s"]
    b = 1 - ease_out(clamp((lt - 0.8) / 1.4))
    track(d, b)
    if lt > 0.4: top_label(frame, "POOF! NO STONES", 400, YEL, 88)
    if lt > 1.0 and b > 0.02:
        for k in range(10):
            x = 60 + k * 105; y = 1250 - 500 * (1 - b) - (k % 3) * 60
            stone(d, x, y, 22, STONE[k % 4], k)

def load_props(frame, d, T, sc):
    lt = T - sc["s"]
    p = ease_out(clamp((lt - 1.5) / 3.0))
    track(d, 0.0, 70 * p)
    if lt > 0.3: top_label(frame, "25 TONNES PER AXLE", 400, YEL, 84)
    if lt > 0.8:
        for x in (250, 830):
            y = 860 + 20 * math.sin(T * 6 + x)
            d.polygon([(x - 40, y), (x + 40, y), (x + 40, y + 60), (x + 70, y + 60), (x, y + 130), (x - 70, y + 60),
                       (x - 40, y + 60)], fill=(240, 80, 60), outline=OUTL)

def rain_props(frame, d, T, sc):
    lt = T - sc["s"]
    m = ease_out(clamp((lt - 1.0) / 3.0))
    track(d, 0.0, 40 + 30 * m, mud=m)
    if lt > 0.3: top_label(frame, "MONSOON", 400, YEL, 100)
    if lt > 3.0: lab_at(frame, "WATER HAS NOWHERE TO GO", 540, 620, WHITE, 56)

def heat_props(frame, d, T, sc):
    lt = T - sc["s"]
    p = ease_out(clamp((lt - 0.8) / 4.0))
    # thermometer
    x = 930
    d.rounded_rectangle([x - 34, 640, x + 34, 980], radius=34, fill=WHITE, outline=OUTL, width=8)
    d.ellipse([x - 64, 940, x + 64, 1068], fill=(240, 80, 50), outline=OUTL, width=8)
    d.rectangle([x - 16, 960 - 290 * (0.25 + 0.7 * p), x + 16, 960], fill=(240, 80, 50))
    # a 1 km rail bar growing
    L0 = 640; L = L0 + 140 * p
    d.rounded_rectangle([90, 1150, 90 + L, 1210], radius=16, fill=RAIL, outline=OUTL, width=6)
    d.line([(100, 1162), (80 + L, 1162)], fill=RAIL_L, width=6)
    if lt > 0.3: top_label(frame, "1 KM RAIL, +40 °C", 400, YEL, 84)
    if lt > 2.8:
        lab_at(frame, "GROWS ~46 CM!", 400, 1050, YEL, 70)
    if lt > 0.6: lab_at(frame, f"+{int(40 * p)} °C", 930, 1110, WHITE, 56)

def buckle_props(frame, d, T, sc):
    lt = T - sc["s"]
    p = ease_out(clamp((lt - 2.0) / 1.2))
    amp = 170 * p
    def off(x): return amp * math.exp(-((x - 540) / 170.0) ** 2)
    # top-down: ballast bed, sleepers across, two rails
    if lt < 1.8:
        d.rectangle([0, 820, W, 1300], fill=(140, 140, 146))
    for x in range(-20, 1110, 70):
        o = off(x)
        d.rectangle([x - 16, 880 - o, x + 16, 1240 - o], fill=SLEEPER, outline=OUTL, width=3)
    for y0 in (960, 1160):
        pts = [(x, y0 - off(x)) for x in range(-20, 1110, 10)]
        d.line(pts, fill=OUTL, width=30); d.line(pts, fill=RAIL_L, width=18)
    if lt > 0.3: top_label(frame, "VIEW FROM ABOVE", 400, WHITE, 76)
    if lt < 1.8: lab_at(frame, "STONES GRIP THE SLEEPERS", 540, 620, YEL, 54)
    else: lab_at(frame, "NO GRIP: BUCKLE!", 540, 620, YEL, 72)

def shape_props(frame, d, T, sc):
    lt = T - sc["s"]
    top_label(frame, "WHY SHARP STONES?", 400, YEL, 84)
    # left: angular pile
    rng = np.random.default_rng(3)
    for k in range(14):
        row = k // 5; col = k % 5
        x = 90 + col * 80 + row * 40; y = 1060 - row * 70
        stone(d, x, y, 48, STONE[k % 4], rng.uniform(0, 6))
    # right: round pebbles rolling apart
    for k in range(9):
        row = k // 4; col = k % 4
        spread = ease_out(clamp((lt - 2.5) / 1.5)) * (col - 1.5) * 60
        x = 680 + col * 80 + row * 40 + spread; y = 1060 - row * 72 + ease_out(clamp((lt - 2.5) / 1.5)) * row * 70
        r = 38
        d.ellipse([x - r, y - r, x + r, y + r], fill=(176, 160, 140), outline=OUTL, width=4)
    if lt > 0.8: lab_at(frame, "ANGULAR: LOCKS", 270, 1170, YEL, 50)
    if lt > 2.2: lab_at(frame, "ROUND: ROLLS", 800, 1170, WHITE, 50)

def hint_props(frame, d, T, sc):
    track(d, 1.0)
    lt = T - sc["s"]
    if lt > 0.4: top_label(frame, "QUIZ TIME", 400, YEL, 80)

def twist_props(frame, d, T, sc):
    lt = T - sc["s"]
    # concrete slab track, no stones
    d.rectangle([0, 1190, W, GROUND_Y], fill=(186, 190, 196), outline=OUTL, width=5)
    for x in range(0, 1100, 260):
        d.rectangle([x + 6, 1150, x + 250, 1190], fill=(214, 216, 222), outline=OUTL, width=4)
    d.rectangle([-10, 1118, 1090, 1150], fill=RAIL, outline=OUTL, width=4)
    d.line([(0, 1126), (1080, 1126)], fill=RAIL_L, width=6)
    if lt > 0.3: top_label(frame, "MUMBAI-AHMEDABAD", 400, YEL, 80)
    if lt > 1.8: lab_at(frame, "BULLET TRAIN: J-SLAB", 540, 610, WHITE, 60)
    if lt > 3.2: lab_at(frame, "ZERO STONES", 540, 700, YEL, 66)

class _Pos:
    pass

def pos_load(T):
    p = ease_out(clamp((T - 14.0 - 1.5) / 3.0))
    return (540, train_y(0.0, 70 * p), TRN)

def pos_rain(T):
    m = ease_out(clamp((T - 21.0 - 1.0) / 3.0))
    return (540, train_y(0.0, 40 + 30 * m) + 3 * math.sin(T * 9), TRN)

S = [
    dict(id="intro", s=0.0, e=4.0),
    dict(id="look", s=4.0, e=11.0, bg_fn=bg_day, clock="ANY TRACK", props=look_props, char="train",
         pos=(540, train_y(1.0, 0), TRN),
         narr="Look under any railway track in India: SLEEPERS, sitting in piles of sharp STONES.", n_at=4.2),
    dict(id="gone", s=11.0, e=14.0, bg_fn=bg_day, clock="SNAP!", props=gone_props,
         narr="Now imagine every STONE just vanishes.", n_at=11.2),
    dict(id="load", s=14.0, e=21.0, bg_fn=bg_day, clock="FREIGHT TRAIN", props=load_props, char="train", pos=pos_load,
         narr="Each axle of a heavy freight wagon can press about 25 TONNES. Stones spread that out.", n_at=14.2,
         say="Why am I SINKING?", say_at=18.4, pitch=180),
    dict(id="rain", s=21.0, e=28.0, bg_fn=bg_rain, clock="MONSOON", props=rain_props, char="train", pos=pos_rain,
         narr="Stones let rain DRAIN away. Without them, the ground under the track turns to MUD.", n_at=21.2),
    dict(id="heat", s=28.0, e=35.0, bg_fn=bg_hot, clock="2:00 PM", props=heat_props,
         narr="Summer! Heat a 1 KM rail by 40 °C and it wants to grow almost HALF A METRE.", n_at=28.2),
    dict(id="buckle", s=35.0, e=42.0, bg_fn=bg_top, clock="UH OH", props=buckle_props,
         narr="Stones GRIP the sleepers. With nothing holding them, hot rails can BUCKLE sideways.", n_at=35.2),
    dict(id="shape", s=42.0, e=49.0, bg_fn=bg_day, clock="FUN FACT", props=shape_props,
         narr="And they're SHARP on purpose: angular stones LOCK together. Round pebbles just ROLL.", n_at=42.2),
    dict(id="hint", s=49.0, e=TW, bg_fn=bg_day, clock="QUIZ TIME", props=hint_props, char="kid",
         pos=(540, 960, 440),
         narr="So every train track in India NEEDS stones... right?", n_at=49.2,
         say="Obviously, STONES!", say_at=53.0, pitch=440),
    dict(id="twist", s=TW, e=67.5, bg_fn=bg_day, clock="PLOT TWIST", props=twist_props, char="train",
         pos=(540, 1118 - 175, TRN), twist=True,
         narr="Twist: India's BULLET TRAIN line is being built on CONCRETE SLAB track from Japan. No stones!",
         n_at=TW + 0.2, narr_y=1560),
    dict(id="outro", s=67.5, e=72.5),
]

def intro_extra(frame, d, T):
    if T >= 1.9:
        p = min(ease_back((T - 1.9) / 0.4), 1.2)
        spr = E.draw_char("train", max(2, int(300 * p)), T, 0.0, False, (0, 0), 1)
        comp(frame, spr, 540 - spr.width / 2, 1400 - spr.height / 2 + 10 * math.sin(T * 2))

cfg = dict(
    total=72.5, scenes=S,
    intro=dict(lines=[
        (title([("WHAT IF", YEL)], 220), 560, 0.2, "pop"),
        (title([("RAIL TRACKS HAD", WHITE)], 110), 770, 0.75, "right"),
        (title([("NO STONES?", YEL)], 160), 915, 1.05, "left"),
    ], extra=intro_extra),
    outro=dict(lines=[(title([("Spotted ", WHITE), ("THE STONES", YEL)], 96), 470, 0.15),
                      (title([("before?", YEL)], 100), 600, 0.45)],
               row=[("train", 1), ("kid", 1), ("auto", 1), ("uncle", "hat"), ("chai", 1)],
               note=label("Never walk on railway tracks!", 50, WHITE)),
    music=[dict(t0=0.2, t1=4.0, drums=False), dict(t0=4.0, t1=21.0, melody=True),
           dict(t0=21.0, t1=42.0, minor=True), dict(t0=42.0, t1=TW - 0.15, melody=True),
           dict(t0=TW + 2.5, t1=72.5, melody=True)],
    drones=[dict(t0=35.0, dur=7.0, g=0.15)],
    fx=[("whoosh", 12.0, 0.3), ("pop", 12.2, 0.2), ("rumble", 15.5, 0.25, dict(dd=4.0)),
        ("crash", 18.0, 0.15), ("waves", 21.3, 0.15, dict(dd=6.0)), ("tick", 29.0, 0.3), ("tick", 31.0, 0.3),
        ("screech", 37.0, 0.25), ("crash", 37.4, 0.2), ("click", 44.5, 0.3), ("ding", 64.0, 0.15)],
)

if __name__ == "__main__":
    E.main(cfg, "what_if_railway_tracks_had_no_stones")
