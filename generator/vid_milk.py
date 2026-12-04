#!/usr/bin/env python3
"""What if staring at milk stopped it boiling over? Facts: the quantum Zeno effect was named by B. Misra and
E. C. G. Sudarshan in a 1977 paper; frequent measurement can hold an unstable quantum state still; it applies only to
systems with distinguishable quantum states, not to classical or macroscopic bodies (Wikipedia 'Quantum Zeno effect',
citing Misra & Sudarshan, J. Math. Phys. 1977). Itano et al. at NIST, 1990, showed it with trapped beryllium (9Be+)
ions and laser pulses (Phys. Rev. A 41, 2295; NIST). Sudarshan was born in Kerala and was nominated for the Nobel
nine times (ThePrint, May 2018). Why milk boils over: water evaporates from the surface, concentrating proteins (mainly
whey proteins, which unfold when heated) and fat into a skin; steam bubbles are stabilised/trapped and the foam rises
(The Kitchn; techno-science.net; Science News Today). Water has no such proteins, so its bubbles burst. Moderate
heat and stirring help (techno-science.net; The Kitchn). Twist: a 'milk watcher' disc sits on the pot's bottom, gathers
small bubbles into big ones that break the skin, and rattles to warn you (techno-science.net)."""
import math
import numpy as np
from PIL import Image, ImageDraw
import engine as E
from engine import YEL, WHITE, OUTL, W, H, title, comp, ease_back, ease_out, clamp, text_sprite
from make_reel import grad, paste_c

TW = 60.0
MILK, MILK_D = (252, 248, 236), (232, 222, 196)
STEEL, STEEL_D, STEEL_L = (186, 192, 204), (140, 146, 160), (226, 230, 238)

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
def kitchen():
    if "k" in _bgc: return _bgc["k"]
    img = grad([(0, (255, 236, 200)), (1, (250, 214, 170))], W, H); d = ImageDraw.Draw(img)
    for y in range(420, 1240, 110):
        for x in range(0, W, 110):
            d.rectangle([x + 3, y + 3, x + 107, y + 107], fill=(250, 244, 232), outline=(220, 206, 186), width=3)
    d.rectangle([60, 520, 330, 760], fill=(130, 190, 230), outline=OUTL, width=8)   # window
    d.line([(195, 520), (195, 760)], fill=OUTL, width=6); d.line([(60, 640), (330, 640)], fill=OUTL, width=6)
    d.rectangle([0, 1290, W, H], fill=(150, 104, 70))
    d.rectangle([0, 1290, W, 1320], fill=(120, 80, 52))
    d.rounded_rectangle([420, 1236, 820, 1296], radius=12, fill=(50, 52, 60), outline=OUTL, width=6)  # stove
    for x in (460, 780):
        d.ellipse([x - 14, 1252, x + 14, 1280], fill=(200, 200, 210), outline=OUTL, width=3)
    _bgc["k"] = img
    return img

def plain(kind):
    if kind in _bgc: return _bgc[kind]
    cols = {"lab": [(0, (40, 46, 90)), (1, (18, 22, 52))],
            "warm": [(0, (255, 214, 160)), (1, (250, 190, 130))]}[kind]
    img = grad(cols, W, H); _bgc[kind] = img
    return img

def bg_k(T): return kitchen()
def bg_lab(T): return plain("lab")
def bg_warm(T): return plain("warm")

# ---------------------------------------------------------------- pot
PX, RIM = 620, 1030

def flame(d, T, cx=PX):
    for k in range(7):
        x = cx - 120 + k * 40; h = 34 + 10 * math.sin(T * 14 + k * 1.7)
        d.polygon([(x - 14, 1240), (x, 1240 - h), (x + 14, 1240)], fill=(80, 150, 255))
        d.polygon([(x - 6, 1240), (x, 1240 - h * 0.55), (x + 6, 1240)], fill=(200, 230, 255))

def pot(d, T, foam=0.0, over=0.0, cx=PX, disc=False):
    """foam: 0..1 rise of foam above the milk line; over: 0..1 overflow down the sides."""
    flame(d, T, cx)
    d.polygon([(cx - 160, RIM), (cx + 160, RIM), (cx + 140, 1236), (cx - 140, 1236)], fill=STEEL, outline=OUTL)
    d.line([(cx - 160, RIM), (cx - 140, 1236)], fill=OUTL, width=7); d.line([(cx + 160, RIM), (cx + 140, 1236)], fill=OUTL, width=7)
    d.line([(cx - 140, 1236), (cx + 140, 1236)], fill=OUTL, width=7)
    d.line([(cx - 110, RIM + 30), (cx - 96, 1210)], fill=STEEL_L, width=10)
    # milk / foam top
    top = RIM + 14 - 120 * foam
    d.ellipse([cx - 160, RIM - 22, cx + 160, RIM + 22], fill=STEEL_D, outline=OUTL, width=6)
    if foam > 0.02:
        rng = np.random.default_rng(int(T * 8))
        d.rectangle([cx - 150, top, cx + 150, RIM + 10], fill=MILK)
        for k in range(16):
            x = cx - 150 + k * 20; r = 22 + 8 * math.sin(T * 7 + k)
            d.ellipse([x - r, top - r, x + r, top + r], fill=MILK, outline=MILK_D, width=3)
    else:
        d.ellipse([cx - 148, RIM - 16, cx + 148, RIM + 16], fill=MILK)
    if over > 0.02:
        for k, x in enumerate((cx - 150, cx - 60, cx + 70, cx + 150)):
            ln = 200 * over * (0.6 + 0.4 * ((k * 37) % 10) / 10)
            d.rounded_rectangle([x - 18, RIM - 10, x + 18, RIM + ln], radius=18, fill=MILK, outline=MILK_D, width=3)
    if disc:
        y = 1190 - 10 * abs(math.sin(T * 18))
        d.ellipse([cx - 60, y - 14, cx + 60, y + 14], fill=(200, 210, 230), outline=OUTL, width=5)

KID_L = (230, 940, 360)

# ---------------------------------------------------------------- props
def home_props(frame, d, T, sc):
    lt = T - sc["s"]
    f = ease_out(clamp((lt - 4.5) / 1.5))
    pot(d, T, foam=f * 0.9, over=clamp((lt - 5.6) / 1.0))
    if lt > 0.5: top_label(frame, "LOOK AWAY FOR 1 SECOND...", 400, YEL, 64)

def stare_props(frame, d, T, sc):
    lt = T - sc["s"]
    pot(d, T, foam=0.05)
    if lt > 0.4: top_label(frame, "THE STARE", 400, YEL, 96)
    if lt > 3.2:
        lab_at(frame, "QUANTUM ZENO EFFECT", 640, 640, WHITE, 60)

def names_props(frame, d, T, sc):
    lt = T - sc["s"]
    if lt > 0.3: top_label(frame, "1977", 420, YEL, 150)
    if lt > 1.4: lab_at(frame, "B. MISRA", 540, 700, WHITE, 76)
    if lt > 2.2: lab_at(frame, "E.C.G. SUDARSHAN", 540, 820, YEL, 76)
    if lt > 3.4: lab_at(frame, "BORN IN KERALA", 540, 960, WHITE, 60)
    if lt > 4.4: lab_at(frame, "NOBEL NOMINEE 9 TIMES", 540, 1060, WHITE, 60)

def atom(d, cx, cy, T, frozen, s=1.0):
    for k in range(3):
        a = k * math.pi / 3
        pts = []
        for t in range(0, 361, 10):
            r = math.radians(t)
            x, y = 220 * s * math.cos(r), 80 * s * math.sin(r)
            pts.append((cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a)))
        d.line(pts, fill=(140, 200, 255), width=6)
    d.ellipse([cx - 44 * s, cy - 44 * s, cx + 44 * s, cy + 44 * s], fill=(255, 120, 90), outline=OUTL, width=6)
    ph = 0.0 if frozen else T * 3.0
    for k in range(3):
        a = k * math.pi / 3; r = ph + k * 2.1
        x, y = 220 * s * math.cos(r), 80 * s * math.sin(r)
        ex, ey = cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a)
        d.ellipse([ex - 18, ey - 18, ex + 18, ey + 18], fill=YEL, outline=OUTL, width=4)

def zeno_props(frame, d, T, sc):
    lt = T - sc["s"]
    frozen = lt > 3.0
    atom(d, 540, 920, T, frozen)
    if lt > 0.3: top_label(frame, "TINY QUANTUM SYSTEM", 400, YEL, 72)
    if frozen and (lt * 4) % 1 < 0.35:
        lab_at(frame, "LOOK!", 540, 620, WHITE, 80)
    if lt > 4.2: lab_at(frame, "FROZEN!", 540, 1180, YEL, 80)

def zeno_over(frame, T, sc):
    lt = T - sc["s"]
    if lt > 3.0 and (lt * 4) % 1 < 0.12:
        fl = Image.new("RGBA", frame.size, (255, 255, 255, 110))
        return Image.alpha_composite(frame.convert("RGBA"), fl).convert(frame.mode)
    return frame

def nist_props(frame, d, T, sc):
    lt = T - sc["s"]
    if lt > 0.3: top_label(frame, "1990, NIST, USA", 400, YEL, 80)
    d.rounded_rectangle([140, 820, 940, 1100], radius=40, outline=(150, 160, 200), width=10)
    for k in range(7):
        x = 230 + k * 105; y = 960 + 12 * math.sin(T * 5 + k)
        glow = 26 + 6 * math.sin(T * 9 + k)
        d.ellipse([x - glow, y - glow, x + glow, y + glow], fill=(120, 230, 200))
        d.ellipse([x - 14, y - 14, x + 14, y + 14], fill=WHITE, outline=OUTL, width=3)
    if (lt * 3) % 1 < 0.4 and lt > 1.2:
        d.line([(0, 960), (W, 960)], fill=(255, 70, 90), width=10)
    if lt > 1.6: lab_at(frame, "BERYLLIUM IONS", 540, 700, WHITE, 66)
    if lt > 3.2: lab_at(frame, "+ LASER PULSES", 540, 1200, YEL, 62)

def nope_props(frame, d, T, sc):
    lt = T - sc["s"]
    f = ease_out(clamp((lt - 1.0) / 2.5))
    pot(d, T, foam=f * 0.95, over=clamp((lt - 3.2) / 1.2))
    if lt > 0.3: top_label(frame, "STARE HARDER...", 400, YEL, 80)

def section(d, T, lt, cx=540, w=640, top=760, bot=1260, trapped=True, fill=MILK):
    d.rectangle([cx - w / 2, top, cx + w / 2, bot], fill=fill)
    d.line([(cx - w / 2, top - 60), (cx - w / 2, bot), (cx + w / 2, bot), (cx + w / 2, top - 60)], fill=OUTL, width=12)
    for x in range(int(cx - w / 2 + 30), int(cx + w / 2 - 10), 60):
        d.polygon([(x - 18, bot + 10), (x, bot + 50 + 8 * math.sin(T * 12 + x)), (x + 18, bot + 10)], fill=(80, 150, 255))
    rng = np.random.default_rng(11)
    for k in range(14):
        x = cx - w / 2 + 40 + rng.uniform(0, w - 80)
        sp = rng.uniform(80, 160); ph = rng.uniform(0, 1)
        y = bot - 30 - ((lt * sp + ph * 500) % (bot - top - 40))
        if trapped: y = max(y, top + 34 + (k % 3) * 22)
        r = 14 + (k % 4) * 4
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255), outline=(170, 180, 200), width=4)

def skin_props(frame, d, T, sc):
    lt = T - sc["s"]
    sk = ease_out(clamp((lt - 1.2) / 2.0))
    section(d, T, lt, trapped=sk > 0.5)
    if sk > 0:
        d.rounded_rectangle([220, 760 - 14 * sk, 860, 760 + 14 * sk], radius=10, fill=(244, 222, 150), outline=OUTL, width=4)
    if lt > 0.3: top_label(frame, "INSIDE THE PATILA", 400, YEL, 76)
    for k in range(4):
        x = 300 + k * 160; y = 745 - ((lt * 40 + k * 15) % 50)
        d.arc([x - 16, y - 30, x + 16, y], 90, 270, fill=WHITE, width=6)
    if lt > 2.6: lab_at(frame, "SKIN: PROTEIN + FAT", 540, 620, WHITE, 62)

def trap_props(frame, d, T, sc):
    lt = T - sc["s"]
    # left: water, bubbles pop at the top
    section(d, T, lt, cx=280, w=380, top=900, bot=1240, trapped=False, fill=(150, 205, 245))
    d.rectangle([92, 900, 468, 1240], fill=None)
    # right: milk, foam rising over the top
    f = ease_out(clamp((lt - 0.8) / 3.5))
    section(d, T, lt, cx=800, w=380, top=900, bot=1240, trapped=True)
    for k in range(10):
        x = 630 + k * 38; y = 900 - 220 * f + 14 * math.sin(T * 6 + k)
        d.ellipse([x - 30, y - 30, x + 30, y + 30], fill=MILK, outline=MILK_D, width=3)
    if f > 0.05: d.rectangle([612, 900 - 220 * f, 988, 900], fill=MILK)
    if lt > 0.3: top_label(frame, "TRAPPED STEAM", 400, YEL, 84)
    lab_at(frame, "WATER", 280, 840 if f < 0.5 else 840, WHITE, 56)
    if lt > 1.0: lab_at(frame, "MILK", 800, 615, YEL, 60)
    if lt > 2.2: lab_at(frame, "POP POP", 280, 760, WHITE, 48)

def twist_props(frame, d, T, sc):
    lt = T - sc["s"]
    pot(d, T, foam=0.0, disc=False)
    if lt > 0.3: top_label(frame, "THE MILK WATCHER", 400, YEL, 84)
    # disc shown big, rattling
    y = 820 - 14 * abs(math.sin(T * 18))
    if lt > 1.2:
        d.ellipse([440, y - 40, 800, y + 40], fill=(200, 210, 230), outline=OUTL, width=8)
        d.ellipse([500, y - 18, 740, y + 18], outline=(150, 160, 190), width=5)
        lab_at(frame, "RATTLE RATTLE", 620, 680, WHITE, 54)
    if lt > 3.4: lab_at(frame, "GOES IN THE POT", 620, 940, YEL, 54)

S = [
    dict(id="intro", s=0.0, e=4.0),
    dict(id="home", s=4.0, e=11.0, bg_fn=bg_k, clock="7:00 AM", props=home_props, char="kid", pos=KID_L,
         look=(1, 0), narr="Every Indian home knows it: look away for ONE second and the milk BOILS OVER.", n_at=4.2,
         say="Just ONE reel...", say_at=6.6, pitch=440),
    dict(id="stare", s=11.0, e=18.0, bg_fn=bg_k, clock="NEW PLAN", props=stare_props, char="kid", pos=KID_L,
         look=(1, 0.3), narr="So you STARE. And physics really has a 'watched pot' rule: the QUANTUM ZENO EFFECT.",
         n_at=11.2),
    dict(id="names", s=18.0, e=25.0, bg_fn=bg_lab, clock="HISTORY", props=names_props,
         narr="It was named in 1977 by B. MISRA and Kerala-born physicist E.C.G. SUDARSHAN.", n_at=18.2),
    dict(id="zeno", s=25.0, e=32.0, bg_fn=bg_lab, clock="THE IDEA", props=zeno_props, overlay=zeno_over,
         narr="Check a tiny QUANTUM system often enough and it changes LESS. It can stay 'FROZEN'.", n_at=25.2),
    dict(id="nist", s=32.0, e=39.0, bg_fn=bg_lab, clock="PROOF", props=nist_props,
         narr="In 1990, scientists at NIST showed it with trapped BERYLLIUM ions and laser pulses.", n_at=32.2),
    dict(id="nope", s=39.0, e=46.0, bg_fn=bg_k, clock="7:05 AM", props=nope_props, char="kid", pos=KID_L,
         look=(1, 0.3), narr="But your stare can't freeze MILK. The effect works on single quantum states, not POTS.",
         n_at=39.2, say="NOOO!", say_at=43.0, pitch=480),
    dict(id="skin", s=46.0, e=53.0, bg_fn=bg_warm, clock="REAL REASON", props=skin_props,
         narr="As milk heats, water EVAPORATES off the top. PROTEINS and FAT left behind form a SKIN.", n_at=46.2),
    dict(id="trap", s=53.0, e=TW, bg_fn=bg_warm, clock="WHOOSH", props=trap_props,
         narr="Steam bubbles get TRAPPED and the foam climbs UP. Water's bubbles just POP.", n_at=53.2),
    dict(id="twist", s=TW, e=67.5, bg_fn=bg_k, clock="PLOT TWIST", props=twist_props, char="kid", pos=KID_L,
         look=(1, 0), twist=True,
         narr="Twist: a 'MILK WATCHER' disc sits in the pot, breaks the bubbles and RATTLES to warn you!",
         n_at=TW + 0.2, narr_y=1560),
    dict(id="outro", s=67.5, e=72.5),
]

def intro_extra(frame, d, T):
    if T >= 1.9:
        p = min(ease_back((T - 1.9) / 0.4), 1.2)
        spr = E.draw_char("chai", max(2, int(280 * p)), T, 0.0, False, (0, 0), 1)
        comp(frame, spr, 540 - spr.width / 2, 1400 - spr.height / 2 + 10 * math.sin(T * 2))

cfg = dict(
    total=72.5, scenes=S,
    intro=dict(lines=[
        (title([("WHAT IF", YEL)], 220), 560, 0.2, "pop"),
        (title([("STARING STOPPED", WHITE)], 110), 770, 0.75, "right"),
        (title([("MILK BOILING?", YEL)], 140), 915, 1.05, "left"),
    ], extra=intro_extra),
    outro=dict(lines=[(title([("Who guards ", WHITE), ("THE MILK", YEL)], 96), 470, 0.15),
                      (title([("in your house?", YEL)], 96), 600, 0.45)],
               row=[("kid", 1), ("chai", 1), ("cow", 1), ("uncle", "hat"), ("ladoo", 1)]),
    music=[dict(t0=0.2, t1=4.0, drums=False), dict(t0=4.0, t1=18.0, melody=True),
           dict(t0=18.0, t1=39.0, minor=True), dict(t0=39.0, t1=TW - 0.15, melody=True),
           dict(t0=TW + 2.5, t1=72.5, melody=True)],
    drones=[dict(t0=25.0, dur=7.0, g=0.15)],
    fx=[("bubbles", 8.5, 0.25, dict(dd=2.5)), ("splash", 9.8, 0.25), ("tick", 12.0, 0.3), ("tick", 14.0, 0.3),
        ("click", 28.0, 0.3), ("click", 29.0, 0.3), ("click", 30.0, 0.3), ("ding", 33.5, 0.15),
        ("bubbles", 41.0, 0.3, dict(dd=4.0)), ("splash", 43.0, 0.3), ("bubbles", 54.0, 0.25, dict(dd=4.0)),
        ("click", 61.4, 0.3), ("click", 61.6, 0.3), ("click", 61.8, 0.3), ("click", 62.0, 0.3)],
)

if __name__ == "__main__":
    E.main(cfg, "what_if_staring_stopped_milk_boiling_over")
