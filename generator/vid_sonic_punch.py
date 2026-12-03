#!/usr/bin/env python3
"""What if you punched at the speed of sound? Facts: elite pro boxers' punches ~25-32 mph (40-51 km/h), i.e. ~11-14 m/s
(topendsports.com punching-speed page). Fastest recorded cricket delivery 161.3 km/h, 2003 (Guinness World Records).
Speed of sound in air ~343 m/s at 20 C (~1,235 km/h): ~7.7x the cricket record, ~24-31x a pro punch. Kinetic energy
scales with speed squared, so ~600-900x the energy (24^2=576, 31^2=961; physics). At the speed of sound, pressure
waves can't outrun the object, so they pile up into a shock wave = sonic boom (standard aerodynamics; Smithsonian NASM
'Breaking the sound barrier'; Bell X-1, 14 Oct 1947). A whip's crack is a small sonic boom: part of the whip goes
supersonic (Science News 'Loud loop'; Sci Am). Mantis shrimp: smasher club peak speed 14-23 m/s in water (Patek et al.
2004 Nature; UC Berkeley news 2004; Patek Lab, Duke), acceleration up to ~10,000 g (National Geographic 2008).
Twist: the strike makes the water vaporise (cavitation); collapsing bubbles release heat, light and sound and give a
second force peak after the club impact (Patek Lab, Duke: four force peaks within 800 microseconds)."""
import math
import numpy as np
from PIL import Image, ImageDraw
import engine as E
from engine import YEL, WHITE, OUTL, W, H, title, draw_char, comp, ease_back, ease_out, clamp, text_sprite
from make_reel import grad

TW = 53.0
SKIN = (240, 190, 150)
SKIN_D = (205, 150, 110)
RED = (230, 70, 70)
SH = (255, 140, 90)
SH_D = (220, 90, 60)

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

def panel(d, x0, y0, x1, y1):
    d.rounded_rectangle([x0, y0, x1, y1], radius=28, fill=(30, 30, 50), outline=OUTL, width=5)

# ---------------------------------------------------------------- backgrounds
_bgc = {}
def gym_bg():
    if "gym" not in _bgc:
        img = grad([(0, (70, 40, 90)), (0.7, (120, 60, 110)), (1, (120, 60, 110))], W, H)
        d = ImageDraw.Draw(img)
        d.rectangle([0, 1300, W, H], fill=(70, 110, 170))
        for y in (700, 820, 940):
            d.line([(0, y), (W, y)], fill=(230, 230, 240), width=8)
        _bgc["gym"] = img
    return _bgc["gym"]

def reef_bg():
    if "reef" not in _bgc:
        img = grad([(0, (50, 150, 200)), (0.6, (24, 90, 150)), (1, (14, 52, 96))], W, H)
        d = ImageDraw.Draw(img)
        d.rectangle([0, 1330, W, H], fill=(214, 190, 140))
        rng = np.random.default_rng(3)
        for k in range(36):
            x = rng.uniform(0, W); y = rng.uniform(0, 1250); r = rng.uniform(2, 5)
            d.ellipse([x - r, y - r, x + r, y + r], fill=(160, 210, 240))
        _bgc["reef"] = img
    return _bgc["reef"]

# ---------------------------------------------------------------- drawings
def fist(d, cx, cy, s, glove=False):
    """Side-on fist pointing right, centred at (cx, cy), s ~ half height."""
    col, dark = ((220, 40, 40), (160, 20, 20)) if glove else (SKIN, SKIN_D)
    # forearm
    d.rounded_rectangle([cx - s * 3.2, cy - s * 0.55, cx - s * 0.6, cy + s * 0.55], radius=int(s * 0.4),
                        fill=col if glove else SKIN, outline=OUTL, width=6)
    if glove:
        d.rectangle([cx - s * 1.2, cy - s * 0.62, cx - s * 0.8, cy + s * 0.62], fill=WHITE, outline=OUTL, width=5)
    d.rounded_rectangle([cx - s, cy - s, cx + s, cy + s], radius=int(s * 0.55), fill=col, outline=OUTL, width=7)
    if not glove:
        for k in range(1, 4):
            y = cy - s + k * s * 0.5
            d.line([(cx + s * 0.15, y), (cx + s * 0.95, y)], fill=dark, width=5)
        d.rounded_rectangle([cx - s * 0.6, cy + s * 0.05, cx + s * 0.3, cy + s * 0.55], radius=int(s * 0.25),
                            fill=col, outline=OUTL, width=5)

def speed_lines(d, x, y, length, n=4, col=WHITE):
    for k in range(n):
        yy = y + (k - (n - 1) / 2) * 40
        d.line([(x - length - k * 30, yy), (x - 40 - k * 10, yy)], fill=col, width=8)

def shock_cone(d, tipx, tipy, T, col=(255, 255, 255), sc=1.0):
    for k in range(3):
        off = (k * 60 + (T * 200) % 60) * sc
        d.line([(tipx - off, tipy), (tipx - off - 360 * sc, tipy - 330 * sc)], fill=col, width=10 - k * 2)
        d.line([(tipx - off, tipy), (tipx - off - 360 * sc, tipy + 330 * sc)], fill=col, width=10 - k * 2)

def mantis(d, cx, cy, s, T, strike=0.0):
    """Mantis shrimp facing right; strike 0..1 swings the club forward."""
    # tail fan
    d.polygon([(cx - s * 2.3, cy), (cx - s * 3.0, cy - s * 0.6), (cx - s * 3.0, cy + s * 0.6)], fill=(90, 190, 120),
              outline=OUTL)
    # segmented body
    for i in range(6):
        x = cx - s * 2.1 + i * s * 0.5
        r = s * (0.38 + 0.04 * i)
        c = (SH, (120, 200, 120), SH_D)[i % 3]
        d.ellipse([x - r, cy - r, x + r, cy + r], fill=c, outline=OUTL, width=5)
    # head
    d.ellipse([cx + s * 0.6, cy - s * 0.55, cx + s * 1.5, cy + s * 0.5], fill=(120, 200, 120), outline=OUTL, width=6)
    # stalked eyes
    for dx in (0.9, 1.3):
        ex, ey = cx + s * dx, cy - s * 1.1
        d.line([(cx + s * dx, cy - s * 0.4), (ex, ey)], fill=OUTL, width=6)
        d.ellipse([ex - s * 0.2, ey - s * 0.2, ex + s * 0.2, ey + s * 0.2], fill=(90, 160, 220), outline=OUTL,
                  width=4)
        d.rectangle([ex - s * 0.13, ey - s * 0.04, ex + s * 0.13, ey + s * 0.04], fill=OUTL)
    # legs
    for i in range(4):
        x = cx - s * 1.4 + i * s * 0.45
        d.line([(x, cy + s * 0.3), (x - s * 0.15, cy + s * 0.85)], fill=OUTL, width=5)
    # club arm
    a = math.radians(-70 + 110 * strike)
    bx, by = cx + s * 1.3, cy + s * 0.2
    ex, ey = bx + math.cos(a) * s * 0.9, by + math.sin(a) * s * 0.9
    d.line([(bx, by), (ex, ey)], fill=SH_D, width=int(s * 0.28))
    d.ellipse([ex - s * 0.3, ey - s * 0.3, ex + s * 0.3, ey + s * 0.3], fill=(240, 90, 120), outline=OUTL, width=5)

def bar(d, frame, y, frac, col, name, val):
    d.rounded_rectangle([120, y, 960, y + 70], radius=20, fill=(40, 40, 60), outline=OUTL, width=4)
    w = max(30, 840 * frac)
    d.rounded_rectangle([120, y, 120 + w, y + 70], radius=20, fill=col, outline=OUTL, width=4)
    lab_at(frame, name, 300, y - 40, WHITE, 44)
    lab_at(frame, val, 760, y - 40, YEL, 44)

# ---------------------------------------------------------------- props
def boxer_props(frame, d, T, sc):
    lt = T - sc["s"]
    ph = (lt * 0.8) % 1
    x = 300 + 380 * ease_out(clamp(ph / 0.35)) - 380 * clamp((ph - 0.6) / 0.4)
    fist(d, x, 1000, 110, glove=True)
    if ph < 0.6: speed_lines(d, x - 220, 1000, 220)
    top_label(frame, "PRO BOXER", 400, WHITE, 90)
    if lt > 1.5:
        panel(d, 260, 1180, 820, 1290)
        lab_at(frame, "~40-50 KM/H", 540, 1235, YEL, 64)

def cricket_props(frame, d, T, sc):
    lt = T - sc["s"]
    x = (lt * 500) % 1400 - 200
    d.ellipse([x - 50, 820, x + 50, 920], fill=(200, 30, 40), outline=OUTL, width=6)
    d.arc([x - 30, 820, x + 30, 920], 300, 60, fill=WHITE, width=4)
    speed_lines(d, x - 40, 870, 260, 3)
    top_label(frame, "FASTEST BALL EVER", 400, WHITE, 74)
    d.rounded_rectangle([80, 960, 1000, 1310], radius=30, fill=(20, 24, 50), outline=OUTL, width=5)
    if lt > 1.0:
        bar(d, frame, 1030, 161.3 / 1235, (120, 200, 120), "CRICKET BALL", "161.3 KM/H")
    if lt > 2.6:
        bar(d, frame, 1200, 1.0 * ease_out(clamp((lt - 2.6) / 1.2)), (90, 170, 250), "SOUND", "~1,235 KM/H")

def target_props(frame, d, T, sc):
    lt = T - sc["s"]
    top_label(frame, "TARGET: SPEED OF SOUND", 400, YEL, 64)
    bar(d, frame, 640, 45 / 1235, RED, "PRO PUNCH", "~45 KM/H")
    bar(d, frame, 820, ease_out(clamp((lt - 0.8) / 1.5)), (90, 170, 250), "YOUR PUNCH", "1,235 KM/H")
    if lt > 2.6:
        p = ease_back(clamp((lt - 2.6) / 0.4))
        l = label("25-30x FASTER", 110, YEL)
        l2 = l.resize((max(2, int(l.width * p)), max(2, int(l.height * p))))
        comp(frame, l2, 540 - l2.width / 2, 1080 - l2.height / 2)

def energy_props(frame, d, T, sc):
    lt = T - sc["s"]
    top_label(frame, "ENERGY = SPEED x SPEED", 400, WHITE, 62)
    n = int(clamp((lt - 0.5) / 3.5) * 90)
    for i in range(n):
        x = 160 + (i % 10) * 85; y = 560 + (i // 10) * 70
        d.ellipse([x - 26, y - 26, x + 26, y + 26], fill=YEL, outline=OUTL, width=4)
    if lt > 3.0:
        panel(d, 190, 1210, 890, 1320)
        lab_at(frame, "~600-900x THE ENERGY", 540, 1265, YEL, 56)

def barrier_props(frame, d, T, sc):
    lt = T - sc["s"]
    p = clamp(lt / 3.0)
    x = 380 + 220 * ease_out(p)
    # pressure rings piling up ahead of the fist
    for k in range(7):
        r = 60 + k * 50 * (1 - 0.75 * p)
        d.arc([x + 120 - r, 980 - r * 2, x + 120 + r, 980 + r * 2], -60, 60, fill=(200, 230, 255), width=6)
    fist(d, x, 980, 100)
    if lt > 3.0:
        shock_cone(d, x + 120, 980, T)
    top_label(frame, "THE SOUND BARRIER", 400, YEL, 76)

def boom_props(frame, d, T, sc):
    lt = T - sc["s"]
    # whip
    pts = []
    for i in range(30):
        t = i / 29
        pts.append((140 + 760 * t, 980 + 220 * math.sin(t * 5 + T * 6) * t))
    d.line([(100, 1060), pts[0]], fill=(120, 70, 40), width=26)
    d.line(pts, fill=(150, 90, 50), width=12, joint="curve")
    tx, ty = pts[-1]
    flash = (T * 1.3) % 1 < 0.25
    if flash:
        for k in range(10):
            a = k * math.pi / 5
            d.line([(tx, ty), (tx + 90 * math.cos(a), ty + 90 * math.sin(a))], fill=YEL, width=8)
        lab_at(frame, "CRACK!", tx - 60, ty - 170, YEL, 90)
    top_label(frame, "MINI SONIC BOOM", 400, WHITE, 80)

def mantis_props(frame, d, T, sc):
    lt = T - sc["s"]
    strike = 1.0 if (lt * 0.9) % 1 < 0.12 else 0.0
    mantis(d, 520, 980, 140, T, strike)
    d.ellipse([820, 1040, 960, 1150], fill=(220, 200, 170), outline=OUTL, width=6)  # snail shell
    d.arc([850, 1060, 930, 1130], 0, 300, fill=OUTL, width=5)
    top_label(frame, "MANTIS SHRIMP", 400, YEL, 90)
    if lt > 2.0:
        panel(d, 170, 1200, 910, 1310)
        lab_at(frame, "UP TO ~10,000 G", 540, 1255, WHITE, 60)

def twist_props(frame, d, T, sc):
    lt = T - sc["s"]
    mantis(d, 430, 1000, 110, T, 1.0)
    # bubbles collapsing with flashes
    for k in range(6):
        ph = (lt * 0.7 + k * 0.17) % 1
        bx = 760 + 60 * math.sin(k * 2.1); by = 950 + k * 30 - 40
        r = 60 * (1 - ph)
        if r > 6:
            d.ellipse([bx - r, by - r, bx + r, by + r], outline=WHITE, width=5)
        else:
            for j in range(8):
                a = j * math.pi / 4
                d.line([(bx, by), (bx + 50 * math.cos(a), by + 50 * math.sin(a))], fill=YEL, width=6)
    top_label(frame, "THE WATER BOILS", 400, YEL, 84)
    if lt > 2.0:
        panel(d, 230, 1200, 850, 1310)
        lab_at(frame, "HIT #1 + HIT #2", 540, 1255, WHITE, 62)

S = [
    dict(id="intro", s=0.0, e=4.0),
    dict(id="boxer", s=4.0, e=11.0, bg_fn=lambda T: gym_bg(), clock="NORMAL", props=boxer_props,
         narr="A top pro boxer's punch hits roughly 40 to 50 KM/H.", n_at=4.2, narr_y=1530),
    dict(id="cricket", s=11.0, e=18.0, bg="stadium", clock="RECORD", props=cricket_props,
         narr="Fastest cricket ball EVER: 161.3 KM/H. Sound is about 7.5x FASTER.", n_at=11.2, narr_y=1530),
    dict(id="target", s=18.0, e=25.0, bg="night", clock="THE GOAL", props=target_props,
         narr="Sound moves at about 1,235 KM/H. That's 25 to 30 TIMES a pro punch!", n_at=18.2, narr_y=1530),
    dict(id="energy", s=25.0, e=32.0, bg="night", clock="POWER", props=energy_props,
         narr="Energy grows with speed SQUARED: about 600 to 900 TIMES the punch.", n_at=25.2, narr_y=1530),
    dict(id="barrier", s=32.0, e=39.0, bg="speed", clock="1,235 KM/H", props=barrier_props,
         narr="Air can't get out of the way fast enough. It piles up into a SHOCKWAVE.", n_at=32.2,
         narr_y=1530),
    dict(id="boom", s=39.0, e=46.0, bg="night", clock="BOOM", props=boom_props,
         narr="Every punch would CRACK like a whip. That snap is a tiny SONIC BOOM!", n_at=39.2, narr_y=1530),
    dict(id="mantis", s=46.0, e=TW, bg_fn=lambda T: reef_bg(), clock="NATURE'S CHAMP", props=mantis_props,
         narr="Nature's fastest punch? The MANTIS SHRIMP: up to about 80 KM/H, underwater!", n_at=46.2,
         narr_y=1530),
    dict(id="twist", s=TW, e=60.0, bg="twist", clock="PLOT TWIST", twist=True, props=twist_props,
         narr="Twist: it strikes so fast the WATER BOILS into bubbles that pop with LIGHT and a 2ND HIT!",
         n_at=TW + 0.2, narr_y=1530, say="Double hit!", say_at=TW + 3.8, pitch=620),
    dict(id="outro", s=60.0, e=65.0),
]

def intro_extra(frame, d, T):
    if T >= 1.7:
        p = min(ease_back((T - 1.7) / 0.5), 1.15)
        x = 300 + 300 * clamp((T - 1.7) / 1.2)
        fist(d, x, 1330, max(4, 80 * p))
        if T > 2.4: shock_cone(d, x + 90, 1330, T, sc=0.45)

cfg = dict(
    total=65.0, scenes=S,
    intro=dict(lines=[
        (title([("WHAT IF", YEL)], 220), 440, 0.2, "pop"),
        (title([("YOU PUNCHED AT", WHITE)], 120), 650, 0.75, "right"),
        (title([("THE SPEED", WHITE)], 130), 790, 1.05, "left"),
        (title([("OF SOUND?", YEL)], 140), 950, 1.35, "pop"),
    ], extra=intro_extra),
    outro=dict(lines=[(title([("Would ", WHITE), ("YOU", YEL), (" want", WHITE)], 96), 470, 0.15),
                      (title([("a sonic punch?", WHITE)], 96), 600, 0.45)],
               row=[("kid", 1), ("fish", 1), ("uncle", 1), ("cat", 1), ("kid", "puff")],
               note=text_sprite([("Just science. ", WHITE), ("Never punch walls or people.", YEL)], 40, stroke=6)),
    music=[dict(t0=0.2, t1=4.0, drums=False), dict(t0=4.0, t1=25.0, melody=True),
           dict(t0=25.0, t1=46.0), dict(t0=46.0, t1=TW - 0.15, drums=False, minor=True),
           dict(t0=TW + 2.0, t1=65.0, melody=True)],
    drones=[dict(t0=46.2, dur=6.5, g=0.05), dict(t0=TW, dur=7.0, g=0.08)],
    fx=[("whoosh", 4.6, 0.3), ("whoosh", 5.85, 0.3), ("whoosh", 7.1, 0.3), ("whoosh", 8.35, 0.3),
        ("crowd", 11.2, 0.12, dict(dd=6.0)), ("ding", 14.0, 0.2),
        ("tick", 19.0, 0.2), ("tick", 20.0, 0.2), ("ding", 21.0, 0.25), ("click", 26.0, 0.2),
        ("click", 27.0, 0.2), ("wind", 32.2, 0.15, dict(dd=6.5)), ("boom", 35.2, 0.4),
        ("crash", 39.4, 0.15), ("boom", 40.6, 0.3), ("boom", 43.0, 0.3), ("bubbles", 46.2, 0.15, dict(dd=6.5)),
        ("pop", 47.3, 0.25), ("pop", 48.4, 0.25), ("bubbles", TW + 0.3, 0.2, dict(dd=6.0)),
        ("pop", TW + 1.0, 0.3), ("pop", TW + 2.4, 0.3)],
)

if __name__ == "__main__":
    E.main(cfg, "what_if_you_punched_at_the_speed_of_sound")
