#!/usr/bin/env python3
"""What if you went to space without a spacesuit? Facts: you would not explode; skin's tight seal stops bursting, eyes
don't burst either (Scientific American, 'Survival in Space Unprotected Is Possible--Briefly'; Space.com, ESA's
Stefaan de Mey). Armstrong limit roughly 18-19 km: pressure below ~6.3 kPa, where water boils at body temperature
37 °C; saliva, tears and the film wetting the lungs boil, blood inside vessels does not (Wikipedia 'Armstrong limit',
US Standard Atmosphere). Everest 8,849 m. Holding your breath would tear the lungs as trapped air expands; empty the
lungs (Sci Am; Space.com). Water in soft tissue vaporises, causing gross swelling (Sci Am: dogs 'like an inflated
goatskin bag', shrank back on repressurisation). Unconscious in under ~15 s from lack of oxygen (Sci Am; ESA via
Space.com: 10-15 s). No instant freezing: body heat isn't easily conducted away in vacuum (Space.com), the same
reason a vacuum flask keeps chai hot. 1965 Brooks AFB dog tests: up to 90 s of near vacuum, all survived; people
can likely survive a couple of minutes with rescue and repressurisation (Sci Am). Twist: 1965 NASA (Houston) vacuum
chamber suit-leak accident: the test subject's last memory was the saliva on his tongue beginning to boil; he
passed out after ~12-15 s and came round at ~27 s when pressure returned (Sci Am; NASA via Wikipedia)."""
import math
from PIL import Image, ImageDraw
import engine as E
from engine import YEL, WHITE, OUTL, W, H, title, draw_char, comp, ease_back, ease_out, clamp, text_sprite

TW = 53.0
RED = (255, 110, 90)
BLUE = (150, 210, 255)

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

def mini(frame, kind, x, y, size, T, state=1, look=(0, 0.2), talk=0.0, rot=0):
    size = max(2, int(size))
    spr = draw_char(kind, size, T, talk, False, look, state)
    if rot: spr = spr.rotate(rot, resample=Image.BICUBIC, expand=False)
    comp(frame, spr, x - size / 2, y - size / 2)

def float_kid(frame, T, x=540, y=960, size=420, rot_speed=12):
    mini(frame, "kid", x + 30 * math.sin(T * 0.9), y + 25 * math.sin(T * 1.3), size, T,
         look=(0.2, -0.1), rot=10 * math.sin(T * 0.7) + rot_speed * 0)

def cross(d, cx, cy, r):
    d.line([(cx - r, cy - r), (cx + r, cy + r)], fill=(230, 50, 50), width=22)
    d.line([(cx - r, cy + r), (cx + r, cy - r)], fill=(230, 50, 50), width=22)

# ---------------------------------------------------------------- props
def myth_props(frame, d, T, sc):
    lt = T - sc["s"]
    float_kid(frame, T, 540, 1000, 420)
    if lt > 0.8:
        s = 1 + 0.08 * math.sin(T * 9)
        lab_at(frame, "KABOOM?", 540, 560, RED, int(110 * s))
    if lt > 3.6:
        cross(d, 540, 560, 150)
        lab_at(frame, "NOPE", 540, 1300, YEL, 80)

def mountain(d, x, base, h, w, col=(120, 120, 140)):
    d.polygon([(x - w, base), (x, base - h), (x + w, base)], fill=col, outline=OUTL)
    d.polygon([(x - w * 0.28, base - h * 0.72), (x, base - h), (x + w * 0.28, base - h * 0.72),
               (x + w * 0.1, base - h * 0.66), (x - w * 0.08, base - h * 0.7)], fill=WHITE)

def limit_props(frame, d, T, sc):
    lt = T - sc["s"]
    base, top = 1300, 520          # 0 km at base, 20 km at top
    km = lambda k: base - (base - top) * k / 20
    d.line([(150, base), (150, top - 20)], fill=WHITE, width=6)
    for k in (0, 5, 10, 15):
        d.line([(135, km(k)), (165, km(k))], fill=WHITE, width=5)
        lab_at(frame, f"{k} KM", 245, km(k), WHITE, 40)
    mountain(d, 600, base, base - km(8.85), 260)
    if lt > 0.6: lab_at(frame, "EVEREST 8.8 KM", 640, km(8.85) - 60, WHITE, 46)
    p = ease_out(clamp((lt - 1.6) / 1.0))
    if p > 0:
        y = km(19)
        d.line([(170, y), (170 + 860 * p, y)], fill=RED, width=10)
        if lt > 2.4: lab_at(frame, "~19 KM: WATER BOILS AT 37 °C", 580, y + 55, YEL, 46)
    if lt > 4.0:
        for k in range(6):
            a = (T * 0.9 + k / 6) % 1
            x = 330 + k * 110; yy = km(19) + 40 - 120 * a
            r = 10 + 8 * a
            d.ellipse([x - r, yy - r, x + r, yy + r], outline=WHITE, width=4)

def lungs(d, cx, cy, s, col=(240, 140, 150)):
    d.rectangle([cx - 10 * s, cy - 150 * s, cx + 10 * s, cy - 40 * s], fill=(220, 220, 230), outline=OUTL, width=4)
    for sgn in (-1, 1):
        x = cx + sgn * 85 * s
        d.ellipse([x - 75 * s, cy - 110 * s, x + 75 * s, cy + 110 * s], fill=col, outline=OUTL, width=7)

def breath_props(frame, d, T, sc):
    lt = T - sc["s"]
    holding = lt < 4.2
    grow = 1.0 + (0.45 * ease_out(clamp((lt - 0.6) / 3.0)) if holding else 0.0)
    wob = 0.03 * math.sin(T * 14) if holding and lt > 2.2 else 0
    lungs(d, 540, 930, 1.45 * (grow + wob), (240, 120, 130) if holding and lt > 2.5 else (240, 160, 170))
    if lt < 4.2:
        top_label(frame, "HOLD YOUR BREATH?", 400, RED, 74)
    else:
        top_label(frame, "BREATHE OUT!", 400, YEL, 90)
        for k in range(4):
            a = ((T - sc["s"] - 4.2) * 1.4 + k / 4) % 1
            d.arc([540 - 60 - 200 * a, 560 - 30 * a, 540 + 60 + 200 * a, 680 + 30 * a], 200, 340,
                  fill=WHITE, width=6)

def swell_props(frame, d, T, sc):
    lt = T - sc["s"]
    g = ease_out(clamp((lt - 0.4) / 2.5))
    size = 360 + 150 * g + 10 * math.sin(T * 5)
    mini(frame, "kid", 540, 980, size, T, state="puff" if g > 0.3 else 1, look=(0, -0.2))
    if lt > 0.6: top_label(frame, "PUFFING UP...", 400, WHITE, 74)
    if lt > 3.8:
        d.rounded_rectangle([200, 1220, 880, 1330], radius=30, fill=(40, 30, 60), outline=OUTL, width=6)
        lab_at(frame, "SKIN HOLDS. NO BOOM", 540, 1275, YEL, 56)

def timer_props(frame, d, T, sc):
    lt = T - sc["s"]
    left = max(0, 15 - int(lt * 2.6))
    float_kid(frame, T, 540, 1060, 380)
    if left > 0:
        lab_at(frame, f"{left} SEC", 540, 560, YEL if left > 5 else RED, 140)
    else:
        lab_at(frame, "LIGHTS OUT", 540, 560, RED, 110)

def dim_overlay(frame, T, sc):
    lt = T - sc["s"]
    a = clamp((lt - 4.6) / 1.2) * 0.45
    if a <= 0: return frame
    return Image.blend(frame, Image.new("RGBA", (W, H), (0, 0, 0, 255)), a)

def flask(d, cx, cy, s=1.0):
    d.rounded_rectangle([cx - 110 * s, cy - 230 * s, cx + 110 * s, cy + 230 * s], radius=int(50 * s),
                        fill=(70, 140, 200), outline=OUTL, width=8)
    d.rounded_rectangle([cx - 70 * s, cy - 290 * s, cx + 70 * s, cy - 220 * s], radius=int(18 * s),
                        fill=(230, 70, 60), outline=OUTL, width=7)
    d.rounded_rectangle([cx - 80 * s, cy - 150 * s, cx + 80 * s, cy + 150 * s], radius=int(30 * s),
                        fill=(110, 180, 235), outline=OUTL, width=5)

def cold_props(frame, d, T, sc):
    lt = T - sc["s"]
    mini(frame, "kid", 330, 1030, 330, T, look=(0.4, -0.1))
    flask(d, 780, 990, 0.9)
    lab_at(frame, "CHAI", 780, 990, WHITE, 52)
    for k in range(3):
        a = (T * 0.7 + k / 3) % 1
        x = 780 + 25 * math.sin(T * 3 + k * 2)
        d.arc([x - 30, 650 - 140 * a, x + 30, 720 - 140 * a], 180, 360, fill=WHITE, width=6)
    if lt > 0.5: top_label(frame, "NO INSTANT FREEZE", 400, BLUE, 76)
    if lt > 3.0: lab_at(frame, "VACUUM KEEPS HEAT IN", 540, 1300, YEL, 58)

def hatch(d, cx, cy, r, open_p):
    d.ellipse([cx - r - 30, cy - r - 30, cx + r + 30, cy + r + 30], fill=(160, 170, 190), outline=OUTL, width=8)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 236, 170), outline=OUTL, width=6)
    w = r * (1 - open_p)
    if w > 4:
        d.ellipse([cx - w, cy - r, cx + w, cy + r], fill=(120, 130, 150), outline=OUTL, width=6)

def rescue_props(frame, d, T, sc):
    lt = T - sc["s"]
    g = ease_out(clamp((lt - 1.0) / 3.0))
    hatch(d, 800, 760, 140, clamp((lt - 0.4) / 1.0))
    x = 300 + 450 * g; y = 1120 - 330 * g
    mini(frame, "kid", x, y, 300 * (1 - 0.35 * g), T, rot=15 * math.sin(T))
    v = min(90, int(lt * 15))
    lab_at(frame, f"{v} SEC", 300, 520, YEL, 100)
    if lt > 4.4: lab_at(frame, "LIKELY SURVIVE", 540, 1300, YEL, 70)

def twist_props(frame, d, T, sc):
    lt = T - sc["s"]
    # big mouth with a tongue and bubbles
    d.rounded_rectangle([220, 860, 860, 1280], radius=200, fill=(120, 30, 40), outline=OUTL, width=10)
    d.ellipse([320, 1060, 760, 1300], fill=(240, 120, 140), outline=OUTL, width=8)
    d.line([(540, 1090), (540, 1200)], fill=(200, 90, 110), width=8)
    for k in range(4):
        d.rounded_rectangle([290 + k * 130, 850, 380 + k * 130, 930], radius=14, fill=WHITE, outline=OUTL, width=5)
    if lt > 0.8:
        for k in range(9):
            a = (T * 1.2 + k / 9) % 1
            x = 380 + (k * 47) % 330 + 10 * math.sin(T * 5 + k)
            y = 1100 - 180 * a
            r = 8 + 14 * a
            d.ellipse([x - r, y - r, x + r, y + r], outline=WHITE, width=5)
    if lt > 0.5: top_label(frame, "NASA TEST, 1965", 400, YEL, 72)

S = [
    dict(id="intro", s=0.0, e=4.0),
    dict(id="myth", s=4.0, e=11.0, bg="space", clock="OOPS, NO SUIT", props=myth_props,
         narr="Movies say you'd EXPLODE in space without a suit. Would you?", n_at=4.2, narr_y=1530),
    dict(id="limit", s=11.0, e=18.0, bg="night", clock="THE BOILING LINE", props=limit_props,
         narr="Above about 19 KM, air is so thin that water BOILS at body temperature.", n_at=11.2,
         narr_y=1530),
    dict(id="breath", s=18.0, e=25.0, bg="space", clock="RULE NO. 1", props=breath_props,
         narr="DON'T hold your breath. Trapped air expands and can TEAR your LUNGS.", n_at=18.2,
         narr_y=1530),
    dict(id="swell", s=25.0, e=32.0, bg="space", clock="SECOND 5", props=swell_props,
         narr="Water in your body turns to vapour. You SWELL up, but your SKIN holds.", n_at=25.2,
         narr_y=1530),
    dict(id="timer", s=32.0, e=39.0, bg="space", clock="SECOND 10", props=timer_props, overlay=dim_overlay,
         narr="No oxygen reaches your brain. You PASS OUT in about 15 SECONDS.", n_at=32.2, narr_y=1530),
    dict(id="cold", s=39.0, e=46.0, bg="space", clock="FROZEN SOLID?", props=cold_props,
         narr="No INSTANT FREEZE: a VACUUM traps heat, just like a chai FLASK.",
         n_at=39.2, narr_y=1530),
    dict(id="rescue", s=46.0, e=TW, bg="space", clock="RESCUE!", props=rescue_props,
         narr="Back inside within about 90 SECONDS? Tests suggest you'd likely SURVIVE.",
         n_at=46.2, narr_y=1530),
    dict(id="twist", s=TW, e=60.0, bg="twist", clock="PLOT TWIST", twist=True, props=twist_props,
         narr="Twist: in a 1965 NASA test, a man felt his SALIVA BOIL. He SURVIVED!",
         n_at=TW + 0.2, narr_y=1530, say="My spit BOILED?!", say_at=TW + 3.6, pitch=600),
    dict(id="outro", s=60.0, e=65.0),
]

def intro_extra(frame, d, T):
    if T >= 1.7:
        p = min(ease_back((T - 1.7) / 0.5), 1.15)
        mini(frame, "kid", 540, 1330, 260 * p, T, look=(0, -0.3), rot=12 * math.sin(T * 1.5))

cfg = dict(
    total=65.0, scenes=S,
    intro=dict(lines=[
        (title([("WHAT IF", YEL)], 220), 440, 0.2, "pop"),
        (title([("YOU WENT TO SPACE", WHITE)], 100), 650, 0.75, "right"),
        (title([("WITHOUT A", WHITE)], 120), 790, 1.05, "left"),
        (title([("SPACESUIT?", YEL)], 150), 950, 1.35, "pop"),
    ], extra=intro_extra),
    outro=dict(lines=[(title([("Would ", WHITE), ("YOU", YEL), (" do a", WHITE)], 90), 470, 0.15),
                      (title([("spacewalk?", WHITE)], 96), 600, 0.45)],
               row=[("kid", 1), ("rocket", 1), ("moon", 1), ("earth", 1), ("kid", "puff")]),
    music=[dict(t0=0.2, t1=4.0, drums=False), dict(t0=4.0, t1=25.0, melody=True),
           dict(t0=25.0, t1=39.0, minor=True), dict(t0=39.0, t1=TW - 0.15, melody=True),
           dict(t0=TW + 2.0, t1=65.0, melody=True)],
    drones=[dict(t0=32.2, dur=6.5, g=0.07), dict(t0=TW, dur=7.0, g=0.08)],
    fx=[("boom", 5.0, 0.25), ("scratch", 7.7, 0.2), ("ding", 14.0, 0.2), ("bubbles", 15.0, 0.15, dict(dd=2.5)),
        ("gasp", 18.6, 0.3), ("heartbeat", 32.4, 0.25, dict(dd=6.0, bpm=70)), ("powerdown", 37.0, 0.25),
        ("whoosh", 47.2, 0.3), ("ding", 50.6, 0.25), ("bubbles", TW + 1.0, 0.25, dict(dd=4.0))],
)

if __name__ == "__main__":
    E.main(cfg, "what_if_you_went_to_space_without_a_spacesuit")
