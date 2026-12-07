#!/usr/bin/env python3
"""What if you stepped into quicksand? Facts: quicksand = fine sand, clay and salt water (National Geographic 2005;
Nature news 050926-9). Bonn's sample came from near Namak Lake, Iran (Nature news). Shear-thinning: looks solid, a small
(~1%) increase in stress raised flow speed by a factor of a million (Nature news; Khaldoun et al., Nature 437:635, 2005).
Density ~2 g/mL vs human ~1 g/mL, so you sink only to about the waist, can't go fully under (NatGeo; Wikipedia
'Quicksand'). Pulling a foot out at 1 cm/s takes about the force needed to lift a medium-size car (NatGeo; Nature news).
Don't have others pull hard, it could hurt you (Bonn via NatGeo). Escape: wriggle legs slowly so water loosens the sand
(NatGeo), lie back to float (Wikipedia). Almost 3% of 1960s films showed characters sinking in mud/sand/clay (Slate
2010, via Wikipedia). Real danger: being trapped near the sea as the tide rises (NatGeo; Nature news); also exposure."""
import math
import numpy as np
from PIL import Image, ImageDraw
import engine as E
from engine import YEL, WHITE, OUTL, W, H, title, comp, ease_back, ease_out, clamp, text_sprite
from make_reel import grad, paste_c

SAND, WET, WET_D = (236, 206, 150), (170, 140, 100), (140, 112, 78)
SURF = 1150   # quicksand surface y
RED = (220, 50, 50)

_txt = {}
def label(txt, size=56, col=WHITE):
    k = (txt, size, col)
    if k not in _txt: _txt[k] = text_sprite([(txt, col)], size, stroke=8)
    return _txt[k]

def top_label(frame, txt, y=380, col=YEL, size=68):
    l = label(txt, size, col); comp(frame, l, 540 - l.width / 2, y)

def lab_at(frame, txt, x, y, col=WHITE, size=52):
    l = label(txt, size, col); comp(frame, l, x - l.width / 2, y - l.height / 2)

# ---------------------------------------------------------------- full-body kid
_draw_orig = E.draw_char
def boy(B, T, talk=0.0, blink=False, look=(0, 0), state=1):
    S = 2 * B
    L = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    u = S / 200.0
    lw = lambda w: max(1, int(round(w * u)))
    def RR(b, fill, r=6):
        d.rounded_rectangle([v * u for v in b], radius=r * u, fill=fill, outline=OUTL, width=lw(2.4))
    wig = math.sin(T * 9) * 4 if state == "wiggle" else 0
    arms_up = state in ("panic", "wiggle")
    # legs
    RR((78 + wig, 146, 96 + wig, 198), (60, 80, 140)); RR((104 - wig, 146, 122 - wig, 198), (60, 80, 140))
    # arms
    if arms_up:
        sw = math.sin(T * 12) * 6
        RR((52, 70 + sw, 70, 122), (242, 194, 152)); RR((130, 70 - sw, 148, 122), (242, 194, 152))
    else:
        RR((54, 98, 72, 146), (242, 194, 152)); RR((128, 98, 146, 146), (242, 194, 152))
    # torso
    RR((66, 94, 134, 154), (240, 120, 60), 12)
    d.line([(100 * u, 98 * u), (100 * u, 150 * u)], fill=(220, 96, 44), width=lw(2))
    L = L.reduce(2)
    head = _draw_orig("kid", int(B * 0.56), T, talk, blink, look, "puff" if state == "panic" else 1)
    comp(L, head, B / 2 - head.width / 2, B * 0.02 - 6)
    return L

def draw_char(kind, B, T, talk=0.0, blink=False, look=(0, 0), state=1):
    if kind == "boy":
        return boy(B, T, talk, blink, look, state)
    return _draw_orig(kind, B, T, talk, blink, look, state)
E.draw_char = draw_char

BOY_B = 640
def cy_for(depth):
    """depth 0 = feet on surface, 1 = waist at surface (waist is 150/200 of the sprite)."""
    return SURF - BOY_B / 2 + depth * BOY_B * 0.25

# ---------------------------------------------------------------- backgrounds
_bgc = {}
def beach():
    if "b" in _bgc: return _bgc["b"]
    img = grad([(0, (120, 190, 240)), (0.55, (210, 236, 250)), (1, (210, 236, 250))], W, H); d = ImageDraw.Draw(img)
    d.rectangle([0, 960, W, 1040], fill=(70, 150, 200))
    for x in range(0, W, 120):
        d.arc([x, 980, x + 100, 1000], 200, 340, fill=WHITE, width=4)
    d.rectangle([0, 1040, W, H], fill=SAND)
    # warning sign
    d.rectangle([952, 900, 964, 1100], fill=(110, 80, 50), outline=OUTL)
    d.polygon([(958, 800), (1040, 940), (876, 940)], fill=(255, 210, 40), outline=OUTL)
    d.line([(958, 840), (958, 900)], fill=OUTL, width=12); d.ellipse([951, 912, 965, 926], fill=OUTL)
    _bgc["b"] = img
    return img

def bg_beach(T): return beach()

def pit_back(frame, d, T, sc):
    d.ellipse([140, SURF - 70, 940, SURF + 70], fill=WET_D, outline=OUTL, width=6)

def pit_front(frame, d, T, sc, wob=0.0):
    d.rectangle([0, SURF, W, 1430], fill=SAND)
    d.chord([140, SURF - 70, 940, SURF + 70], 0, 180, fill=WET, outline=OUTL, width=6)
    d.rectangle([146, SURF - 2, 934, SURF + 4], fill=WET)
    for k in range(4):
        r = 60 + k * 70 + 30 * ((T * 0.6) % 1.0) + wob * 20 * math.sin(T * 8 + k)
        d.arc([540 - r * 1.6, SURF - r * 0.18 + 10, 540 + r * 1.6, SURF + r * 0.18 + 10], 0, 180,
              fill=(196, 168, 124), width=4)

# ---------------------------------------------------------------- props per scene
def movie_props(frame, d, T, sc):
    lt = T - sc["s"]
    d.rounded_rectangle([110, 470, 970, 1000], radius=10, fill=(230, 230, 220), outline=OUTL, width=8)
    d.rectangle([130, 820, 950, 980], fill=(140, 110, 70))
    sink = clamp((lt - 0.6) / 4.0)
    hy = 760 + 220 * sink
    if hy < 960: d.rectangle([520, hy, 560, 975], fill=(242, 194, 152), outline=OUTL, width=4)
    d.ellipse([500, hy - 50, 580, hy + 10], fill=(242, 194, 152), outline=OUTL, width=4)
    d.rectangle([130, 820, 950, 980], fill=(140, 110, 70))
    d.rectangle([130, 820, 950, 830], fill=(110, 84, 50))
    for k in range(10):
        x = 100 + k * 100
        d.ellipse([x, 1010, x + 70, 1070], fill=(40, 20, 40))
    if lt > 2.6: lab_at(frame, "1960s: ~3% OF FILMS!", 540, 400, YEL, 64)

def recipe_props(frame, d, T, sc):
    pit_back(frame, d, T, sc)
    lt = T - sc["s"]
    if lt > 0.4: top_label(frame, "SAND + CLAY + SALT WATER", 380, YEL, 62)

def depth_pos(d0, d1, t0, dur=2.0):
    def f(T):
        k = ease_out(clamp((T - t0) / dur))
        return (540, cy_for(d0 + (d1 - d0) * k), BOY_B)
    return f

def liquefy_props(frame, d, T, sc):
    pit_back(frame, d, T, sc)
    lt = T - sc["s"]
    if lt > 0.4: top_label(frame, "1% MORE PUSH", 380, YEL, 80)
    if lt > 1.4: lab_at(frame, "1,000,000x FASTER FLOW", 540, 590, WHITE, 58)
def front_wobble(frame, d, T, sc): pit_front(frame, d, T, sc, wob=1.0)
def front(frame, d, T, sc): pit_front(frame, d, T, sc)

def density_props(frame, d, T, sc):
    pit_back(frame, d, T, sc)
    lt = T - sc["s"]
    if lt > 0.4: top_label(frame, "QUICKSAND: ~2x DENSER", 380, YEL, 70)
    if lt > 1.4: lab_at(frame, "THAN YOUR BODY", 540, 590, WHITE, 58)

def car(d, x, y, wd):
    h = wd * 0.32
    d.rounded_rectangle([x, y - h * 0.55, x + wd, y], radius=18, fill=(60, 140, 220), outline=OUTL, width=6)
    d.polygon([(x + wd * 0.2, y - h * 0.55), (x + wd * 0.32, y - h), (x + wd * 0.7, y - h), (x + wd * 0.82, y - h * 0.55)],
              fill=(60, 140, 220), outline=OUTL)
    d.polygon([(x + wd * 0.28, y - h * 0.58), (x + wd * 0.36, y - h * 0.9), (x + wd * 0.66, y - h * 0.9), (x + wd * 0.74, y - h * 0.58)],
              fill=(190, 230, 250), outline=OUTL)
    for wx in (x + wd * 0.22, x + wd * 0.78):
        d.ellipse([wx - wd * 0.09, y - wd * 0.09, wx + wd * 0.09, y + wd * 0.09], fill=(40, 40, 46), outline=OUTL, width=5)

def stuck_props(frame, d, T, sc):
    pit_back(frame, d, T, sc)
    lt = T - sc["s"]
    if lt > 0.4: top_label(frame, "PULL ONE FOOT OUT", 380, WHITE, 70)
    if lt > 1.6:
        k = ease_back(clamp((lt - 1.6) / 0.4))
        lift = 30 * math.sin(T * 4)
        if k > 0.05:
            car(d, 150 - 110 * k, 920 + lift, 240 * k)
        lab_at(frame, "= LIFTING A CAR!", 540, 590, YEL, 70)

def uncle_x(T, s):
    return 160 + 20 * math.sin(T * 10) if T - s > 1.0 else 160

def pull_props(frame, d, T, sc):
    pit_back(frame, d, T, sc)
    lt = T - sc["s"]
    ux = uncle_x(T, sc["s"])
    if lt > 0.6:
        d.line([(ux + 60, 1000), (430, 900)], fill=(150, 110, 60), width=10)
    if lt > 0.4:
        spr = E.draw_char("uncle", 260, T, 0, False, (0.6, 0), "angry" if lt > 3 else 1)
        comp(frame, spr, ux - 130, 1000 - 130)
    if lt > 2.0:
        lab_at(frame, "DON'T YANK!", 540, 420, RED, 96)

def escape_rot(T):
    return -62 * ease_out(clamp((T - 49.5) / 2.0))

def escape_pos(T):
    k = ease_out(clamp((T - 49.5) / 2.0))
    return (540 + 60 * k, cy_for(1.0) - 110 * k, BOY_B)

def escape_props(frame, d, T, sc):
    pit_back(frame, d, T, sc)
    lt = T - sc["s"]
    if lt > 0.4: top_label(frame, "1. WIGGLE SLOWLY", 380, YEL, 76)
    if lt > 3.4: lab_at(frame, "2. LEAN BACK + FLOAT", 540, 590, WHITE, 64)

def escape_state(T):
    return "wiggle" if T < 49.5 else 1

def hint_props(frame, d, T, sc):
    lt = T - sc["s"]
    if lt > 0.4: top_label(frame, "TOTALLY SAFE THEN?", 400, YEL, 80)

def tide_props(frame, d, T, sc): pit_back(frame, d, T, sc)

def tide_after(frame, d, T, sc):
    pit_front(frame, d, T, sc)
    lt = T - sc["s"]
    lvl = SURF + 60 - 220 * ease_out(clamp((lt - 1.0) / 4.0))
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    od.rectangle([0, lvl, W, 1450], fill=(60, 140, 210, 170))
    for x in range(0, W, 110):
        od.arc([x, lvl - 14, x + 110, lvl + 14], 180, 360, fill=(230, 245, 255, 230), width=6)
    frame.alpha_composite(ov)
    if lt > 0.3: top_label(frame, "HIGH TIDE!", 380, YEL, 100)

TW = 60.0
S = [
    dict(id="intro", s=0.0, e=4.0),
    dict(id="movies", s=4.0, e=11.0, bg="cinema", clock="MOVIE NIGHT", props=movie_props,
         narr="Films show quicksand swallowing people WHOLE. In the 1960s, about 3% of films did it!", n_at=4.2),
    dict(id="recipe", s=11.0, e=18.0, bg_fn=bg_beach, clock="REAL QUICKSAND", props=recipe_props,
         props_after=front, char="boy", pos=(540, cy_for(0.0), BOY_B),
         narr="Real quicksand is fine SAND, CLAY and SALTY water. It looks SOLID.", n_at=11.2),
    dict(id="liquefy", s=18.0, e=25.0, bg_fn=bg_beach, clock="STEP 1", props=liquefy_props,
         props_after=front_wobble, char="boy", state="panic", pos=depth_pos(0.0, 0.45, 18.6),
         narr="Step on it and it turns LIQUID. A tiny extra push makes it flow a MILLION times faster.",
         n_at=18.2, narr_y=1530),
    dict(id="density", s=25.0, e=32.0, bg_fn=bg_beach, clock="GOOD NEWS", props=density_props,
         props_after=front, char="boy", pos=depth_pos(0.45, 1.0, 25.5),
         narr="Quicksand is about TWICE as dense as you, so you sink only to your WAIST.", n_at=25.2,
         ),
    dict(id="stuck", s=32.0, e=39.0, bg_fn=bg_beach, clock="BAD NEWS", props=stuck_props,
         props_after=front, char="boy", state="panic", pos=(540, cy_for(1.0), BOY_B),
         narr="But sand packs round your legs. Pulling a foot out takes the force to lift a CAR!",
         n_at=32.2, narr_y=1530),
    dict(id="pull", s=39.0, e=46.0, bg_fn=bg_beach, clock="HELP?", props=pull_props,
         props_after=front, char="boy", state="panic", pos=(600, cy_for(1.0), BOY_B),
         narr="So DON'T let friends yank you out hard. That much pulling could HURT you.", n_at=39.2),
    dict(id="escape", s=46.0, e=53.0, bg_fn=bg_beach, clock="ESCAPE PLAN", props=escape_props,
         props_after=front, char="boy", state=escape_state, pos=escape_pos, rot=escape_rot,
         narr="WIGGLE your legs slowly so water seeps in, then lean BACK and float.", n_at=46.2),
    dict(id="hint", s=53.0, e=TW, bg_fn=bg_beach, clock="QUIZ TIME", props=hint_props, char="uncle", state="hat",
         pos=(540, 1060, 460),
         narr="So quicksand can't really hurt you... right?", n_at=53.2,
         say="Easy! Just FLOAT!", say_at=56.0, pitch=200, bubble_y=700),
    dict(id="twist", s=TW, e=67.5, bg_fn=bg_beach, clock="PLOT TWIST", props=tide_props, props_after=tide_after,
         char="boy", state="panic", pos=(540, cy_for(1.0), BOY_B), twist=True,
         narr="Twist: the real danger is the TIDE. Stuck near the sea, rising water is deadly.",
         n_at=TW + 0.2, narr_y=1530),
    dict(id="outro", s=67.5, e=72.5),
]

def intro_extra(frame, d, T):
    if T >= 1.9:
        p = min(ease_back((T - 1.9) / 0.4), 1.2)
        spr = boy(max(2, int(380 * p)), T, 0.0, False, (0, 0), "panic")
        top = 1300 - spr.height / 2 + 10 * math.sin(T * 2)
        keep = int(max(1, min(spr.height, 1470 - top)))
        comp(frame, spr.crop((0, 0, spr.width, keep)), 540 - spr.width / 2, top)
        d.chord([300, 1420, 780, 1520], 0, 180, fill=WET, outline=OUTL, width=6)
        d.rectangle([306, 1468, 774, 1472], fill=WET)
        d.ellipse([300, 1420, 780, 1520], outline=OUTL, width=6)

cfg = dict(
    total=72.5, scenes=S,
    intro=dict(lines=[
        (title([("WHAT IF", YEL)], 220), 560, 0.2, "pop"),
        (title([("YOU STEPPED", WHITE)], 120), 770, 0.75, "right"),
        (title([("INTO ", WHITE), ("QUICKSAND?", YEL)], 110), 915, 1.05, "left"),
    ], extra=intro_extra),
    outro=dict(lines=[(title([("Would ", WHITE), ("YOU", YEL), (" stay", WHITE)], 100), 470, 0.15),
                      (title([("calm and wiggle?", YEL)], 96), 600, 0.45)],
               row=[("kid", "puff"), ("uncle", "hat"), ("cow", 1), ("pigeon", 1), ("kid", 1)],
               note=text_sprite([("Near the sea? Obey warning signs, call for help.", WHITE)], 40, stroke=6)),
    music=[dict(t0=0.2, t1=4.0, drums=False), dict(t0=4.0, t1=18.0, melody=True),
           dict(t0=18.0, t1=25.0, minor=True), dict(t0=25.0, t1=32.0, melody=True),
           dict(t0=32.0, t1=46.0, minor=True), dict(t0=46.0, t1=TW - 0.15, melody=True),
           dict(t0=TW + 2.5, t1=72.5, melody=True)],
    drones=[dict(t0=18.0, dur=7.0, g=0.15)],
    fx=[("gasp", 5.0, 0.4), ("seagulls", 11.4, 0.3), ("waves", 11.4, 0.2, dict(dd=6.0)),
        ("splash", 18.8, 0.3), ("bubbles", 19.5, 0.3, dict(dd=3.0)), ("ding", 27.0, 0.2),
        ("rumble", 33.8, 0.3, dict(dd=2.0)), ("pop", 34.0, 0.3), ("screech", 41.0, 0.2),
        ("bubbles", 46.5, 0.25, dict(dd=3.0)), ("waves", TW + 1.0, 0.4, dict(dd=6.0))],
)

if __name__ == "__main__":
    E.main(cfg, "what_if_you_stepped_into_quicksand")
