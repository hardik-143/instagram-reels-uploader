#!/usr/bin/env python3
"""What if a glass drop beat a hammer? Prince Rupert's drop. Facts: made by dropping molten glass into cold water; the
outside solidifies first, leaving a tadpole shape with a long thin tail; the head survives hammer blows and even a
bullet; snipping the tail makes the drop disintegrate explosively into powder; the crack races at 1,450-1,900 m/s
(Wikipedia 'Prince Rupert's drop', citing Chandrasekar & Chaudhri 1994). Compressive surface stress of 400-700 MPa
(~4,000-7,000 atmospheres) in a skin about 10% of the head's diameter; the head took up to 15,000 N between tungsten
carbide plates (Aben, Anton, Ois, Viswanathan, Chandrasekar, Chaudhri, Appl. Phys. Lett. 109, 231903, 2016; Purdue
news, 10 May 2017). 15,000 N ~ the weight of 1.5 tonnes. Prince Rupert brought the drops to Britain in 1660 and gave
them to Charles II, who passed them to the Royal Society in 1661; Hooke described them in Micrographia, 1665
(Wikipedia; Folger 'Collation'). Twist: the drops probably inspired toughened glass (quench patent, 1874, Wikipedia);
tempered glass is heated then cooled fast, surface in compression and core in tension, ~4-5x stronger than ordinary
glass, and shatters into small granular pieces, used for car side windows (ScienceABC). Safety: molten glass is
dangerous and broken drops fly; on-screen and caption say don't try it."""
import math
import numpy as np
from PIL import Image, ImageDraw
import engine as E
from engine import YEL, WHITE, OUTL, W, H, title, comp, ease_back, ease_out, clamp, text_sprite
from make_reel import grad

TW = 60.0
RED = (240, 70, 80)
GLASS, GLASS_D, GLASS_L = (170, 225, 245), (110, 170, 200), (240, 252, 255)
ORANGE = (255, 150, 40)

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
def plain(kind):
    if kind in _bgc: return _bgc[kind]
    cols = {"lab": [(0, (34, 40, 96)), (1, (14, 16, 48))],
            "work": [(0, (70, 60, 80)), (1, (36, 30, 44))],
            "warm": [(0, (255, 210, 150)), (1, (245, 170, 110))],
            "road": [(0, (150, 200, 240)), (1, (110, 160, 210))]}[kind]
    img = grad(cols, W, H); d = ImageDraw.Draw(img)
    if kind in ("work", "lab"):
        d.rectangle([0, 1240, W, H], fill=(60, 50, 50) if kind == "work" else (30, 34, 70))
        d.rectangle([0, 1240, W, 1262], fill=(40, 34, 34) if kind == "work" else (20, 22, 50))
    if kind == "road":
        d.rectangle([0, 1180, W, H], fill=(80, 84, 92))
        for x in range(40, W, 240): d.rectangle([x, 1300, x + 120, 1318], fill=(240, 240, 240))
    _bgc[kind] = img
    return img

def bg_lab(T): return plain("lab")
def bg_work(T): return plain("work")
def bg_warm(T): return plain("warm")
def bg_road(T): return plain("road")

# ---------------------------------------------------------------- drop
def drop(d, cx, cy, s=1.0, ang=0.0, tail=1.0, glow=False):
    """Tadpole: round head at (cx, cy), tail curling out to the right."""
    r = 80 * s
    pts = []
    n = 26
    for k in range(n + 1):
        t = k / n
        L = r + 420 * s * t * tail
        w = r * (1 - t) ** 1.6 * 0.95 + 4 * s
        x = cx + L * math.cos(ang) + 60 * s * math.sin(t * 3.2) * t
        y = cy - L * math.sin(ang) - 40 * s * t * t
        pts.append((x, y, w))
    if tail > 0.02:
        for (x, y, w) in pts:
            d.ellipse([x - w, y - w, x + w, y + w], fill=OUTL)
        for (x, y, w) in pts:
            ww = max(1, w - 6)
            d.ellipse([x - ww, y - ww, x + ww, y + ww], fill=ORANGE if glow else GLASS)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=ORANGE if glow else GLASS, outline=OUTL, width=7)
    d.ellipse([cx - r * 0.55, cy - r * 0.6, cx - r * 0.15, cy - r * 0.2], fill=(255, 240, 200) if glow else GLASS_L)

def hammer(d, x, y, ang):
    """Hammer pivoting at handle end (x, y); ang in radians, 0 = pointing left."""
    L = 380
    hx, hy = x - L * math.cos(ang), y - L * math.sin(ang)
    d.line([(x, y), (hx, hy)], fill=(160, 100, 60), width=34)
    d.line([(x, y), (hx, hy)], fill=OUTL, width=4)
    px, py = -math.sin(ang), math.cos(ang)
    c = [(hx + px * 90 - math.cos(ang) * 40, hy + py * 90 - math.sin(ang) * 40),
         (hx + px * 90 + math.cos(ang) * 40, hy + py * 90 + math.sin(ang) * 40),
         (hx - px * 90 + math.cos(ang) * 40, hy - py * 90 + math.sin(ang) * 40),
         (hx - px * 90 - math.cos(ang) * 40, hy - py * 90 - math.sin(ang) * 40)]
    d.polygon(c, fill=(150, 156, 170), outline=OUTL)

def make_props(frame, d, T, sc):
    lt = T - sc["s"]
    # bucket of water
    d.rectangle([330, 1000, 750, 1240], fill=(90, 160, 230), outline=OUTL, width=8)
    d.rectangle([336, 1000, 744, 1040], fill=(140, 200, 245))
    # crucible
    d.polygon([(470, 560), (610, 560), (590, 660), (490, 660)], fill=(120, 110, 110), outline=OUTL)
    t = (lt * 0.8) % 1.0
    y = 670 + 330 * t * t
    d.ellipse([524, y - 22, 556, y + 22], fill=ORANGE, outline=OUTL, width=4)
    d.line([(540, 660), (540, max(660, y - 30))], fill=ORANGE, width=6)
    if lt > 0.3: top_label(frame, "MOLTEN GLASS + COLD WATER", 380, YEL, 60)
    if lt > 2.0:
        drop(d, 380, 860, 0.45)
    if lt > 3.4: lab_at(frame, "DON'T TRY THIS AT HOME", 540, 1120, RED, 50)

def hammer_props(frame, d, T, sc):
    lt = T - sc["s"]
    drop(d, 420, 1040, 1.0)
    cyc = (lt % 1.6) / 1.6
    ang = math.radians(-50 + 60 * (1 - abs(1 - 2 * cyc)) ** 3)
    a = math.radians(10) if cyc > 0.45 and cyc < 0.6 else ang
    hammer(d, 900, 760, -a)
    if lt > 0.3: top_label(frame, "HIT THE HEAD", 380, YEL, 84)
    if lt > 2.0 and 0.45 < cyc < 0.7: lab_at(frame, "CLANG!", 300, 840, WHITE, 70)
    if lt > 3.5: lab_at(frame, "NOT A SCRATCH", 540, 1230, YEL, 56)

def press_props(frame, d, T, sc):
    lt = T - sc["s"]
    p = ease_out(clamp((lt - 0.8) / 2.0))
    top = 780 + 160 * p
    d.rectangle([260, 720, 300, 1240], fill=(110, 110, 130), outline=OUTL, width=5)
    d.rectangle([780, 720, 820, 1240], fill=(110, 110, 130), outline=OUTL, width=5)
    d.rectangle([240, top - 60, 840, top], fill=(150, 156, 170), outline=OUTL, width=7)
    d.rectangle([240, 1180, 840, 1240], fill=(150, 156, 170), outline=OUTL, width=7)
    r = 80; s = 1.0
    drop(d, 540, 1180 - r, s, tail=0.0)
    if lt > 0.3: top_label(frame, "SQUEEZE TEST", 380, YEL, 84)
    if lt > 2.6: lab_at(frame, "15,000 NEWTONS", 540, 560, WHITE, 64)
    if lt > 3.8: lab_at(frame, "= 1.5 TONNES", 540, 640, YEL, 60)

def snap_props(frame, d, T, sc):
    lt = T - sc["s"]
    if lt < 3.0:
        drop(d, 400, 1000, 1.0)
        if lt > 1.5:
            d.line([(820, 830), (880, 900)], fill=RED, width=10)
            d.line([(880, 830), (820, 900)], fill=RED, width=10)
    else:
        rng = np.random.default_rng(int(lt * 10))
        k = clamp((lt - 3.0) / 1.2)
        for i in range(70):
            a = rng.uniform(0, 2 * math.pi); rr = rng.uniform(0, 1) * 420 * ease_out(k)
            x, y = 540 + rr * math.cos(a), 1000 + rr * math.sin(a) * 0.7
            s = rng.uniform(4, 12)
            d.polygon([(x, y - s), (x + s, y), (x, y + s), (x - s, y)], fill=GLASS_L, outline=GLASS_D)
        if lt > 3.2: lab_at(frame, "BOOM!", 540, 760, WHITE, 110)
    if lt > 0.3: top_label(frame, "NOW SNAP THE TAIL...", 380, YEL, 76)

def speed_props(frame, d, T, sc):
    lt = T - sc["s"]
    if lt > 0.3: top_label(frame, "CRACK SPEED", 380, YEL, 84)
    rows = [("SOUND", 0.18, WHITE), ("CRACK", 1.0, YEL)]
    for i, (name, f, col) in enumerate(rows):
        y = 760 + i * 220
        p = clamp((lt - 1.0 - i * 0.8) / 1.6)
        L = 760 * f * ease_out(p)
        d.rounded_rectangle([160, y - 40, 160 + max(L, 10), y + 40], radius=40, fill=col, outline=OUTL, width=6)
        lab_at(frame, name, 160 + 110, y - 90, WHITE, 52)
    if lt > 2.8: lab_at(frame, "UP TO 1.9 KM A SECOND", 540, 1230, WHITE, 58)

def stress_props(frame, d, T, sc):
    lt = T - sc["s"]
    cx, cy, R = 540, 850, 270
    p = clamp((lt - 0.8) / 1.5)
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(90, 170, 230), outline=OUTL, width=8)
    d.ellipse([cx - R * 0.8, cy - R * 0.8, cx + R * 0.8, cy + R * 0.8], fill=GLASS)
    for k in range(12):
        a = k * math.pi / 6; r1 = R + 70 - 20 * p; r2 = R + 10
        x1, y1 = cx + r1 * math.cos(a), cy + r1 * math.sin(a)
        x2, y2 = cx + r2 * math.cos(a), cy + r2 * math.sin(a)
        if p > 0: d.line([(x1, y1), (x2, y2)], fill=YEL, width=10)
    if lt > 0.3: top_label(frame, "THE SECRET: A SQUEEZED SKIN", 380, YEL, 58)
    if lt > 2.6: lab_at(frame, "~7,000 ATMOSPHERES", 540, 1225, WHITE, 60)

def inside_props(frame, d, T, sc):
    lt = T - sc["s"]
    cx, cy, R = 540, 850, 270
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(90, 170, 230), outline=OUTL, width=8)
    d.ellipse([cx - R * 0.8, cy - R * 0.8, cx + R * 0.8, cy + R * 0.8], fill=GLASS)
    p = 0.5 + 0.5 * math.sin(lt * 5)
    for k in range(8):
        a = k * math.pi / 4; r1 = 40; r2 = 150 + 20 * p
        d.line([(cx + r1 * math.cos(a), cy + r1 * math.sin(a)), (cx + r2 * math.cos(a), cy + r2 * math.sin(a))],
               fill=RED, width=10)
    if lt > 0.3: top_label(frame, "INSIDE: PULLING APART", 380, YEL, 66)
    if lt > 2.4: lab_at(frame, "SPRING-LOADED", 540, 1225, WHITE, 60)

def history_props(frame, d, T, sc):
    lt = T - sc["s"]
    if lt > 0.3: top_label(frame, "1660", 400, YEL, 150)
    if lt > 1.4: lab_at(frame, "PRINCE RUPERT", 540, 680, WHITE, 76)
    if lt > 2.4: lab_at(frame, "KING CHARLES II", 540, 800, WHITE, 70)
    if lt > 3.4: lab_at(frame, "ROYAL SOCIETY", 540, 920, YEL, 76)
    if lt > 2.0: drop(d, 420, 1120, 0.55)

def twist_props(frame, d, T, sc):
    lt = T - sc["s"]
    # car door with side window
    d.rounded_rectangle([170, 700, 910, 1180], radius=60, fill=(220, 60, 70), outline=OUTL, width=8)
    if lt < 2.5:
        d.polygon([(260, 760), (820, 760), (820, 960), (200, 960)], fill=(170, 220, 245), outline=OUTL)
    else:
        d.polygon([(260, 760), (820, 760), (820, 960), (200, 960)], fill=(40, 50, 70), outline=OUTL)
        for x in range(230, 820, 34):
            for y in range(780, 950, 34):
                if (x + y) % 3: d.rectangle([x, y, x + 22, y + 22], fill=(180, 225, 245), outline=GLASS_D)
    if lt > 0.3: top_label(frame, "TEMPERED GLASS", 380, YEL, 84)
    if lt > 3.0: lab_at(frame, "TINY CUBES, NOT KNIVES", 540, 1235, WHITE, 54)

KID_L = (220, 960, 340)

S = [
    dict(id="intro", s=0.0, e=4.0),
    dict(id="make", s=4.0, e=11.0, bg_fn=bg_work, clock="THE RECIPE", props=make_props,
         narr="Drip MOLTEN glass into cold WATER and you get a glass TADPOLE: PRINCE RUPERT'S DROP.", n_at=4.2),
    dict(id="hammer", s=11.0, e=18.0, bg_fn=bg_work, clock="TEST 1", props=hammer_props,
         narr="Hit its HEAD with a hammer... nothing. It has even survived a BULLET.", n_at=11.2),
    dict(id="press", s=18.0, e=25.0, bg_fn=bg_lab, clock="TEST 2", props=press_props,
         narr="In a lab, a head took up to 15,000 NEWTONS. That's like 1.5 TONNES pressing down.", n_at=18.2),
    dict(id="snap", s=25.0, e=32.0, bg_fn=bg_work, clock="TEST 3", props=snap_props,
         narr="Now just SNAP the thin TAIL... and the whole drop BURSTS into POWDER!", n_at=25.2),
    dict(id="speed", s=32.0, e=39.0, bg_fn=bg_lab, clock="HOW FAST?", props=speed_props,
         narr="The crack races through at up to 1.9 KM a SECOND. That's over 5x the SPEED OF SOUND.", n_at=32.2),
    dict(id="stress", s=39.0, e=46.0, bg_fn=bg_lab, clock="WHY?", props=stress_props,
         narr="The outside cooled FIRST and got squeezed TIGHT: about 7,000 ATMOSPHERES.", n_at=39.2),
    dict(id="inside", s=46.0, e=53.0, bg_fn=bg_lab, clock="THE CATCH", props=inside_props,
         narr="But the INSIDE is pulling APART. Crack the tail and all that energy LETS GO.", n_at=46.2),
    dict(id="history", s=53.0, e=TW, bg_fn=bg_warm, clock="HISTORY", props=history_props,
         narr="In 1660 PRINCE RUPERT brought them to Britain. The King gave them to the ROYAL SOCIETY.", n_at=53.2),
    dict(id="twist", s=TW, e=67.5, bg_fn=bg_road, clock="PLOT TWIST", props=twist_props, twist=True,
         narr="Twist: car side windows use the SAME trick. TEMPERED glass breaks into tiny CUBES!",
         n_at=TW + 0.2, narr_y=1540),
    dict(id="outro", s=67.5, e=72.5),
]

def intro_extra(frame, d, T):
    if T >= 1.9:
        p = min(ease_back((T - 1.9) / 0.4), 1.2)
        dd = ImageDraw.Draw(frame)
        drop(dd, 400, 1400 + 10 * math.sin(T * 2), 0.6 * p)

cfg = dict(
    total=72.5, scenes=S,
    intro=dict(lines=[
        (title([("WHAT IF", YEL)], 220), 560, 0.2, "pop"),
        (title([("GLASS BEAT", WHITE)], 130), 770, 0.75, "right"),
        (title([("A HAMMER?", YEL)], 150), 915, 1.05, "left"),
    ], extra=intro_extra),
    outro=dict(lines=[(title([("Which test shocked ", WHITE)], 86), 470, 0.15),
                      (title([("YOU most?", YEL)], 110), 600, 0.45)],
               row=[("kid", 1), ("uncle", "hat"), ("auto", 1), ("samosa", 1), ("ladoo", 1)]),
    music=[dict(t0=0.2, t1=4.0, drums=False), dict(t0=4.0, t1=25.0, melody=True),
           dict(t0=25.0, t1=39.0, minor=True), dict(t0=39.0, t1=TW - 0.15, melody=True),
           dict(t0=TW + 2.5, t1=72.5, melody=True)],
    drones=[dict(t0=39.0, dur=7.0, g=0.15)],
    fx=[("splash", 6.5, 0.3), ("bubbles", 7.0, 0.2, dict(dd=2.0)),
        ("click", 12.2, 0.4), ("click", 13.8, 0.4), ("click", 15.4, 0.4), ("click", 17.0, 0.4),
        ("rumble", 19.0, 0.25, dict(dd=2.5)), ("crash", 28.1, 0.45), ("whoosh", 33.0, 0.3), ("whoosh", 34.0, 0.3),
        ("crash", 62.6, 0.3)],
)

if __name__ == "__main__":
    E.main(cfg, "what_if_glass_beat_a_hammer")
