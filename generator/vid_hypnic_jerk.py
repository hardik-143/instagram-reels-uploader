#!/usr/bin/env python3
"""What if your brain thought you were falling? (hypnic jerks). Facts: Sleep Foundation 'Hypnic Jerks' (updated
25 Jul 2025): up to 70% of people experience them; they happen as you transition from wakefulness to sleep; a type
of myoclonus; often a falling feeling, flashing lights, banging/snapping sounds or a dream; generally harmless;
theory that as muscles relax the brain 'mistakenly assumes you're really falling'; triggers: caffeine, nicotine,
late vigorous exercise, sleep deprivation, stress; tips: caffeine under 400 mg/day, last cup at least 8 hours before
bed. Mental Floss (Dec 2024, citing Medical News Today and AASM): 60-70% of people; root cause still a mystery;
AASM: see a doctor if the jerks, or fear of them, make you lose sleep. Twist: Cleveland Clinic 'Myoclonus' lists
sleep myoclonus (hypnic jerks) and hiccups as typical forms of myoclonus."""
import math
from PIL import Image, ImageDraw
import engine as E
from engine import YEL, WHITE, OUTL, W, H, title, draw_char, comp, ease_back, ease_out, clamp, text_sprite

TW = 53.0
RED = (235, 70, 60)
BLANKET = (90, 120, 200)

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

def bed(frame, d, T, jolt=0.0, x=540, y=1150):
    d.rounded_rectangle([x - 470, y - 40, x + 470, y + 280], radius=24, fill=(150, 100, 70), outline=OUTL, width=6)
    d.rounded_rectangle([x - 360, y - 120, x - 140, y - 20], radius=40, fill=(245, 245, 250), outline=OUTL, width=5)
    mini(frame, "kid", x - 250, y - 150 - jolt, 230, T, 1, (0.3, -0.4) if jolt > 5 else (0.2, 0.2))
    d.rounded_rectangle([x - 170, y - 90 - jolt * 0.4, x + 370, y + 40], radius=30, fill=BLANKET, outline=OUTL,
                        width=6)

def zzz(frame, x, y, T):
    for k in range(3):
        u = (T * 0.6 + k / 3) % 1
        lab_at(frame, "z", x + 60 * u + 30 * k, y - 160 * u, WHITE, 44 + 18 * k)

def brain(d, cx, cy, r, glow):
    d.ellipse([cx - r, cy - 0.72 * r, cx + r, cy + 0.72 * r], fill=(240, 170, 190), outline=OUTL, width=7)
    for k in range(3):
        d.arc([cx - 0.7 * r + k * 0.35 * r, cy - 0.5 * r, cx - 0.2 * r + k * 0.35 * r, cy + 0.1 * r], 200, 340,
              fill=(200, 110, 140), width=6)
    if glow:
        for k in range(8):
            a = k * math.pi / 4
            d.line([(cx + math.cos(a) * r * 1.1, cy + math.sin(a) * r * 0.85),
                    (cx + math.cos(a) * r * 1.35, cy + math.sin(a) * r * 1.05)], fill=YEL, width=8)

def meter(d, frame, x, y, w, h, frac):
    d.rounded_rectangle([x, y, x + w, y + h], radius=20, fill=(40, 40, 60), outline=OUTL, width=6)
    d.rounded_rectangle([x + 8, y + 8, x + 8 + max(4, (w - 16) * frac), y + h - 8], radius=14, fill=YEL)

# ---------------------------------------------------------------- props
def drift_props(frame, d, T, sc):
    lt = T - sc["s"]
    jolt = 0
    if 3.4 < lt < 4.4: jolt = 90 * math.sin(math.pi * (lt - 3.4))
    bed(frame, d, T, jolt)
    if lt < 3.3: zzz(frame, 330, 960, T)
    if lt > 3.4:
        lab_at(frame, "JOLT!", 540, 700, RED, 110)

def name_props(frame, d, T, sc):
    lt = T - sc["s"]
    lab_at(frame, "HYPNIC JERK", 540, 660, YEL, 96)
    n = 10
    k_on = 7 if lt > 2.2 else 0
    for k in range(n):
        x = 135 + k * 90
        on = k < k_on
        mini(frame, "kid", x, 1050, 86, T, 1, (0, 0))
        if on: d.ellipse([x - 12, 975, x + 12, 999], fill=YEL, outline=OUTL, width=3)
    if lt > 2.2: lab_at(frame, "UP TO 7 IN 10 PEOPLE", 540, 1200, WHITE, 58)

def edge_props(frame, d, T, sc):
    lt = T - sc["s"]
    lab_at(frame, "AWAKE", 220, 900, WHITE, 56)
    lab_at(frame, "ASLEEP", 860, 900, WHITE, 56)
    f = ease_out(clamp((lt - 0.4) / 3.0)) * 0.55
    meter(d, frame, 140, 960, 800, 110, f)
    if lt > 3.0:
        x = 140 + 800 * 0.55
        d.polygon([(x - 26, 1120), (x + 26, 1120), (x, 1080)], fill=RED, outline=OUTL)
        lab_at(frame, "RIGHT HERE!", x, 1180, RED, 60)

def fall_props(frame, d, T, sc):
    lt = T - sc["s"]
    glow = lt > 2.0 and int(T * 5) % 2 == 0
    brain(d, 300, 900, 170, glow)
    if lt > 1.0: lab_at(frame, "MUSCLES RELAX...", 300, 1110, WHITE, 46)
    if lt > 2.0:
        fy = 820 + ((lt - 2.0) * 260) % 400
        mini(frame, "kid", 790, fy, 200, T, "puff", (0, -0.5))
        for k in range(4):
            d.line([(720 + k * 45, fy - 180), (720 + k * 45, fy - 110)], fill=WHITE, width=5)
        lab_at(frame, "\"I'M FALLING!\"", 760, 700, YEL, 56)

def flash_props(frame, d, T, sc):
    lt = T - sc["s"]
    bed(frame, d, T, 0)
    if lt > 1.0 and int(lt * 3) % 2 == 0:
        d.polygon([(540, 560), (580, 680), (700, 690), (600, 760), (640, 880), (540, 800), (440, 880),
                   (480, 760), (380, 690), (500, 680)], fill=(255, 250, 200), outline=OUTL)
    if lt > 1.0: lab_at(frame, "FLASH!", 230, 650, YEL, 70)
    if lt > 2.6: lab_at(frame, "BANG!", 850, 650, RED, 70)
    if lt > 3.8: lab_at(frame, "SNAP!", 850, 790, WHITE, 60)

def trig_props(frame, d, T, sc):
    lt = T - sc["s"]
    items = [("CAFFEINE", 300, 700), ("STRESS", 780, 700), ("LATE WORKOUT", 300, 1150), ("LOW SLEEP", 780, 1150)]
    for i, (t, x, y) in enumerate(items):
        if lt > 0.5 + i * 1.0:
            p = min(ease_back(clamp((lt - 0.5 - i * 1.0) / 0.4)), 1.1)
            d.rounded_rectangle([x - 210 * p, y - 150 * p, x + 210 * p, y + 150 * p], radius=30,
                                fill=(60, 50, 90), outline=OUTL, width=6)
            if p > 0.8:
                lab_at(frame, t, x, y + 90, YEL, 46)
                if i == 0: mini(frame, "chai", x, y - 30, 150, T, 1)
                elif i == 1: mini(frame, "uncle", x, y - 30, 150, T, "angry")
                elif i == 2: mini(frame, "kid", x, y - 30, 150, T, "puff")
                else:
                    mini(frame, "moon", x, y - 30, 150, T, 1)

def tip_props(frame, d, T, sc):
    lt = T - sc["s"]
    mini(frame, "chai", 300, 980, 260, T, 1)
    lab_at(frame, "LAST CHAI", 300, 1180, WHITE, 52)
    if lt > 1.5:
        lab_at(frame, "8 HOURS", 780, 940, YEL, 90)
        lab_at(frame, "BEFORE BED", 780, 1040, WHITE, 52)
    if lt > 3.0: top_label(frame, "HARMLESS", 600, YEL, 80)

def twist_props(frame, d, T, sc):
    lt = T - sc["s"]
    hic = lt > 1.2 and int(T * 2.5) % 2 == 0
    mini(frame, "kid", 300, 1000 - (40 if hic else 0), 300, T, "puff" if hic else 1, (0.3, 0))
    if lt > 1.2: lab_at(frame, "HIC!", 300, 780, YEL, 80)
    mini(frame, "kid", 790, 1000, 300, T, 1, (-0.3, -0.4))
    if lt > 2.2: lab_at(frame, "JOLT!", 790, 780, RED, 80)
    if lt > 3.2: lab_at(frame, "= MYOCLONUS", 540, 1270, WHITE, 70)

S = [
    dict(id="intro", s=0.0, e=4.0),
    dict(id="drift", s=4.0, e=11.0, bg="bedroom", clock="11:47 PM", props=drift_props,
         narr="You're drifting off to sleep... then you FALL and JOLT awake!", n_at=4.2, narr_y=1530),
    dict(id="name", s=11.0, e=18.0, bg="night", clock="IT HAS A NAME", props=name_props,
         narr="It's called a HYPNIC JERK. Up to 70% of people get them.", n_at=11.2, narr_y=1530),
    dict(id="edge", s=18.0, e=25.0, bg="night", clock="WHEN?", props=edge_props,
         narr="It strikes right as your brain slips from AWAKE into SLEEP.", n_at=18.2, narr_y=1530),
    dict(id="fall", s=25.0, e=32.0, bg="night", clock="ONE THEORY", props=fall_props,
         narr="One theory: your muscles relax, and your brain thinks you're really FALLING.", n_at=25.2,
         narr_y=1530),
    dict(id="flash", s=32.0, e=39.0, bg="bedroom", clock="SPECIAL EFFECTS", props=flash_props,
         narr="Some people even see a FLASH or hear a BANG or SNAP as it hits.", n_at=32.2, narr_y=1530),
    dict(id="trig", s=39.0, e=46.0, bg="night", clock="MORE LIKELY AFTER", props=trig_props,
         narr="They're more common after late CAFFEINE, STRESS, hard late WORKOUTS or too little SLEEP.",
         n_at=39.2, narr_y=1530),
    dict(id="tip", s=46.0, e=TW, bg="night", clock="GOOD NEWS", props=tip_props,
         narr="They're usually HARMLESS. Tip: have your last CHAI at least 8 HOURS before bed.", n_at=46.2,
         narr_y=1530),
    dict(id="twist", s=TW, e=60.0, bg="twist", clock="PLOT TWIST", twist=True, props=twist_props,
         narr="Twist: HICCUPS are its cousin! Both are quick muscle twitches called MYOCLONUS.", n_at=TW + 0.2,
         narr_y=1530),
    dict(id="outro", s=60.0, e=65.0),
]

def intro_extra(frame, d, T):
    if T >= 1.6:
        p = min(ease_back((T - 1.6) / 0.5), 1.15)
        drop = 60 * math.sin(T * 4) if T > 2.2 else 0
        mini(frame, "kid", 540, 1220 + drop, 300 * p + 2, T, "puff" if T > 2.2 else 1, (0, -0.4))

cfg = dict(
    total=65.0, scenes=S,
    intro=dict(lines=[
        (title([("WHAT IF", YEL)], 220), 480, 0.2, "pop"),
        (title([("YOUR BRAIN THOUGHT", WHITE)], 100), 690, 0.75, "right"),
        (title([("YOU WERE FALLING?", YEL)], 110), 820, 1.05, "left"),
    ], extra=intro_extra),
    outro=dict(lines=[(title([("Do ", WHITE), ("YOU", YEL), (" get the", WHITE)], 96), 470, 0.15),
                      (title([("falling jolt?", WHITE)], 96), 600, 0.45)],
               row=[("kid", 1), ("uncle", 1), ("moon", 1), ("chai", 1), ("kid", "puff")]),
    music=[dict(t0=0.2, t1=4.0, drums=False), dict(t0=4.0, t1=7.3, drums=False, melody=True, g=0.7),
           dict(t0=8.0, t1=25.0, melody=True), dict(t0=25.0, t1=39.0, minor=True),
           dict(t0=39.0, t1=TW - 0.15, melody=True), dict(t0=TW + 2.0, t1=65.0, melody=True)],
    drones=[dict(t0=TW, dur=7.0, g=0.12)],
    fx=[("crash", 7.4, 0.35), ("gasp", 7.6, 0.3), ("ding", 13.4, 0.2), ("tick", 21.5, 0.2), ("whoosh", 27.2, 0.3),
        ("click", 33.0, 0.3), ("boom", 34.6, 0.25), ("pop", 39.6, 0.25), ("pop", 40.6, 0.25), ("pop", 41.6, 0.25),
        ("pop", 42.6, 0.25), ("ding", 47.6, 0.2), ("pop", TW + 1.2, 0.25), ("pop", TW + 2.2, 0.25)],
)

if __name__ == "__main__":
    E.main(cfg, "what_if_your_brain_thought_you_were_falling")
