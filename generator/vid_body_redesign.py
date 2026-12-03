#!/usr/bin/env python3
"""What if you could redesign your body? (Human 2.0 format). Facts: the vertebrate retina is 'back-to-front': light
passes through nerve cells and blood vessels before reaching photoreceptors; the optic nerve leaves through a hole in
the retina (the blind spot); octopus and squid photoreceptors are wired from behind, so they have no blind spot
(National Geographic, 'Living optic fibres bypass the retina's incompetent design'). Food and air share the throat
(pharynx); the epiglottis flap covers the windpipe when you swallow (Cleveland Clinic 'Epiglottis'; MedlinePlus).
In 2020 low back pain affected 619 million people and is the single leading cause of disability worldwide (WHO fact
sheet). Humans (and other apes, some monkeys, guinea pigs) can't make vitamin C: the gulonolactone oxidase gene is
present but broken (pseudogene); dogs and cats make their own (Nature Scitable 'The mystery of vitamin C'). The
recurrent laryngeal nerve loops around the aorta near the heart before going back up to the voice box; in giraffes
this is a ~4.5 m detour (BBC Discover Wildlife). Twist: the appendix may be a 'safe house' for helpful gut bacteria
that can reboot the gut after severe diarrhoea (Duke Health 2007, J. Theoretical Biology; a hypothesis, so hedged)."""
import math
from PIL import Image, ImageDraw
import engine as E
from engine import YEL, WHITE, OUTL, W, H, title, draw_char, comp, ease_back, ease_out, clamp, text_sprite
from vid_octopus import octopus

TW = 53.0
RED = (230, 70, 70)
PINK = (240, 160, 160)
NERVE = (250, 220, 90)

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

def mini(frame, kind, x, y, size, T, state=1, look=(0, 0.2)):
    size = max(2, int(size))
    comp(frame, draw_char(kind, size, T, 0, False, look, state), x - size / 2, y - size / 2)

def fix_tag(frame, n):
    lab_at(frame, f"FIX #{n}", 540, 400, YEL, 96)

# ---------------------------------------------------------------- props
def retina(d, T, lt, hole=False, behind=False):
    """Light comes from the left; sensors are the purple rods on the right."""
    x_sens = 700
    for k in range(9):
        y = 640 + k * 62
        d.rounded_rectangle([x_sens, y, x_sens + 120, y + 44], radius=18, fill=(150, 110, 220), outline=OUTL,
                            width=4)
    # wires
    wx = 860 if behind else 600
    for k in range(9):
        y = 662 + k * 62
        if hole and 3 <= k <= 5:
            continue
        d.line([(x_sens + (120 if behind else 0), y), (wx, y)], fill=NERVE, width=8)
    # cable bundle leaving
    d.line([(wx, 662), (wx, 1158)], fill=NERVE, width=14)
    if hole:
        d.rectangle([x_sens - 4, 830, x_sens + 124, 1000], fill=(20, 20, 40))
        d.line([(wx, 915), (wx + (120 if not behind else 120), 915), (980, 915)], fill=NERVE, width=24)
    # light rays
    for k in range(4):
        y = 680 + k * 140
        x = 150 + ((lt * 300 + k * 90) % 500)
        d.line([(x - 80, y), (x, y)], fill=YEL, width=10)
        d.polygon([(x, y - 16), (x + 28, y), (x, y + 16)], fill=YEL)

def eye_props(frame, d, T, sc):
    lt = T - sc["s"]
    fix_tag(frame, 1)
    retina(d, T, lt)
    if lt > 1.0:
        lab_at(frame, "WIRES", 600, 590, NERVE, 50)
        lab_at(frame, "SENSORS", 760, 1250, (200, 170, 250), 50)

def blind_props(frame, d, T, sc):
    lt = T - sc["s"]
    retina(d, T, lt, hole=True)
    top_label(frame, "THE BLIND SPOT", 400, YEL, 90)
    if lt > 1.0:
        p = ease_back(clamp((lt - 1.0) / 0.4))
        r = 90 * p
        d.ellipse([760 - r, 915 - r, 760 + r, 915 + r], outline=RED, width=10)
    if lt > 2.5:
        panel(d, 160, 1220, 920, 1320)
        lab_at(frame, "ONE IN EACH EYE", 540, 1270, WHITE, 56)

def octo_props(frame, d, T, sc):
    lt = T - sc["s"]
    p = ease_back(clamp(lt / 0.6))
    octopus(frame, 540, 860, 150 * p, T, look=(0.4, 0.1))
    top_label(frame, "WIRED FROM BEHIND", 400, YEL, 80)
    if lt > 2.0:
        panel(d, 200, 1240, 880, 1340)
        lab_at(frame, "NO BLIND SPOT", 540, 1290, (120, 230, 150), 64)

def throat_props(frame, d, T, sc):
    lt = T - sc["s"]
    fix_tag(frame, 2)
    # one shared pipe splitting into two
    d.rounded_rectangle([470, 540, 610, 820], radius=40, fill=PINK, outline=OUTL, width=7)
    d.polygon([(470, 800), (610, 800), (420, 1220), (330, 1220)], fill=(150, 200, 240), outline=OUTL)
    d.polygon([(470, 800), (610, 800), (790, 1220), (700, 1220)], fill=PINK, outline=OUTL)
    lab_at(frame, "AIR", 340, 1150, WHITE, 50)
    lab_at(frame, "FOOD", 830, 1150, WHITE, 50)
    # flap
    closed = (lt * 0.7) % 1 < 0.5
    if closed:
        d.line([(470, 800), (560, 850)], fill=RED, width=18)
    else:
        d.line([(470, 800), (430, 720)], fill=RED, width=18)
    # samosa bit going down
    by = 600 + ((lt * 300) % 600)
    bx = 540 + (0 if by < 820 else (by - 820) * 0.55)
    d.polygon([(bx - 30, by + 20), (bx + 30, by + 20), (bx, by - 30)], fill=(230, 170, 70), outline=OUTL)
    if lt > 2.0: lab_at(frame, "FLAP", 330, 760, RED, 52)

def back_props(frame, d, T, sc):
    lt = T - sc["s"]
    fix_tag(frame, 3)
    # S-curved spine
    for k in range(12):
        y = 560 + k * 52
        x = 540 + 50 * math.sin(k / 11 * 2 * math.pi)
        hurt = k >= 9 and (T * 3) % 1 < 0.5
        d.rounded_rectangle([x - 70, y, x + 70, y + 40], radius=14, fill=RED if hurt else (240, 230, 210),
                            outline=OUTL, width=5)
    if lt > 1.5:
        panel(d, 150, 1210, 930, 1320)
        lab_at(frame, "No.1 CAUSE OF DISABILITY", 540, 1265, YEL, 50)

def vitc_props(frame, d, T, sc):
    lt = T - sc["s"]
    fix_tag(frame, 4)
    mini(frame, "dog", 300, 820, 340, T, state="wink" if (T % 2) < 0.3 else 1)
    lab_at(frame, "MAKES IT", 300, 1030, (120, 230, 150), 52)
    mini(frame, "kid", 780, 820, 340, T)
    lab_at(frame, "CAN'T", 780, 1030, RED, 52)
    if lt > 2.5:
        for k, col in enumerate(((150, 200, 90), (250, 160, 40), (150, 200, 90))):
            x = 400 + k * 140
            d.ellipse([x - 50, 1120, x + 50, 1220], fill=col, outline=OUTL, width=5)
        panel(d, 190, 1240, 890, 1330)
        lab_at(frame, "SO WE EAT IT: AMLA, ORANGES", 540, 1285, WHITE, 42)

def giraffe(d, x, y, T):
    sp = (235, 180, 80); dk = (170, 110, 50)
    d.rounded_rectangle([x - 150, y, x + 150, y + 170], radius=60, fill=sp, outline=OUTL, width=6)
    for lx in (-120, -50, 50, 120):
        d.rectangle([x + lx - 14, y + 150, x + lx + 14, y + 330], fill=sp, outline=OUTL, width=5)
    d.polygon([(x + 70, y + 20), (x + 130, y + 30), (x + 230, y - 470), (x + 180, y - 480)], fill=sp, outline=OUTL)
    d.ellipse([x + 160, y - 560, x + 330, y - 450], fill=sp, outline=OUTL, width=6)
    d.ellipse([x + 230, y - 530, x + 256, y - 504], fill=OUTL)
    for k in range(6):
        sx = x - 100 + (k % 3) * 80; sy = y + 40 + (k // 3) * 60
        d.ellipse([sx - 22, sy - 18, sx + 22, sy + 18], fill=dk)

def nerve_props(frame, d, T, sc):
    lt = T - sc["s"]
    fix_tag(frame, 5)
    giraffe(d, 380, 1100, T)
    p = clamp((lt - 0.8) / 3.0)
    # nerve: head -> down the neck -> loop at chest -> back up to throat
    path = [(570, 570), (440, 1110), (390, 1160), (430, 1190), (470, 1130), (600, 620)]
    segs = len(path) - 1
    upto = p * segs
    for i in range(segs):
        if upto <= i: break
        f = min(1.0, upto - i)
        a, b = path[i], path[i + 1]
        d.line([a, (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)], fill=NERVE, width=10)
    if lt > 3.8:
        panel(d, 560, 1180, 1000, 1280)
        lab_at(frame, "~4.5 M DETOUR", 780, 1230, YEL, 54)

def twist_props(frame, d, T, sc):
    lt = T - sc["s"]
    # gut + appendix
    d.rounded_rectangle([300, 880, 780, 1000], radius=60, fill=PINK, outline=OUTL, width=7)
    d.rounded_rectangle([300, 880, 420, 1180], radius=60, fill=PINK, outline=OUTL, width=7)
    d.rounded_rectangle([370, 1160, 420, 1310], radius=25, fill=(250, 140, 150), outline=OUTL, width=6)
    # little bacteria hiding in the appendix
    for k in range(4):
        y = 1190 + k * 28 + 6 * math.sin(T * 4 + k)
        d.ellipse([382, y - 10, 408, y + 10], fill=(120, 230, 150), outline=OUTL, width=3)
    top_label(frame, "THE APPENDIX", 400, YEL, 90)
    if lt > 2.0:
        panel(d, 470, 1180, 990, 1280)
        lab_at(frame, "SAFE HOUSE?", 730, 1230, (120, 230, 150), 56)

S = [
    dict(id="intro", s=0.0, e=4.0),
    dict(id="eye", s=4.0, e=11.0, bg="night", clock="EYES", props=eye_props,
         narr="Your EYES are wired BACKWARDS: light passes the wires before the sensors.", n_at=4.2,
         narr_y=1530),
    dict(id="blind", s=11.0, e=18.0, bg="night", clock="EYES", props=blind_props,
         narr="Where the wires exit, there's a BLIND SPOT. Your brain fills it in!", n_at=11.2, narr_y=1530),
    dict(id="octo", s=18.0, e=25.0, bg="sea", clock="UPGRADE", props=octo_props,
         narr="Copy the OCTOPUS: its eyes are wired from behind. ZERO blind spots.", n_at=18.2, narr_y=1530),
    dict(id="throat", s=25.0, e=32.0, bg="night", clock="THROAT", props=throat_props,
         narr="Food and air share ONE tube. A tiny FLAP guards your windpipe.", n_at=25.2, narr_y=1530),
    dict(id="back", s=32.0, e=39.0, bg="night", clock="BACK", props=back_props,
         narr="Low back pain hit 619 MILLION people in 2020. Top cause of DISABILITY.", n_at=32.2,
         narr_y=1530),
    dict(id="vitc", s=39.0, e=46.0, bg="day", clock="VITAMIN C", props=vitc_props,
         narr="Dogs MAKE their own vitamin C. Yours? The gene is there but BROKEN.", n_at=39.2, narr_y=1530),
    dict(id="nerve", s=46.0, e=TW, bg="day", clock="WIRING", props=nerve_props,
         narr="A voice-box nerve loops down around the HEART. In giraffes: ~4.5 M extra!", n_at=46.2,
         narr_y=1580),
    dict(id="twist", s=TW, e=60.0, bg="twist", clock="PLOT TWIST", twist=True, props=twist_props,
         narr="Twist: don't delete your APPENDIX. It may be a SAFE HOUSE for good gut bacteria!",
         n_at=TW + 0.2, narr_y=1530, say="Keep it!", say_at=TW + 3.8, pitch=620),
    dict(id="outro", s=60.0, e=65.0),
]

def intro_extra(frame, d, T):
    if T >= 1.7:
        p = min(ease_back((T - 1.7) / 0.5), 1.15)
        lab = label("HUMAN 2.0", 90, (120, 230, 150))
        l2 = lab.resize((max(2, int(lab.width * p)), max(2, int(lab.height * p))))
        comp(frame, l2, 540 - l2.width / 2, 1300 - l2.height / 2)

cfg = dict(
    total=65.0, scenes=S,
    intro=dict(lines=[
        (title([("WHAT IF", YEL)], 220), 440, 0.2, "pop"),
        (title([("YOU COULD", WHITE)], 130), 650, 0.75, "right"),
        (title([("REDESIGN", WHITE)], 140), 800, 1.05, "left"),
        (title([("YOUR BODY?", YEL)], 140), 960, 1.35, "pop"),
    ], extra=intro_extra),
    outro=dict(lines=[(title([("What would ", WHITE), ("YOU", YEL)], 96), 470, 0.15),
                      (title([("upgrade first?", WHITE)], 96), 600, 0.45)],
               row=[("kid", 1), ("dog", 1), ("uncle", 1), ("heart", 1), ("kid", "puff")],
               note=text_sprite([("Fun science, ", WHITE), ("not medical advice.", YEL)], 40, stroke=6)),
    music=[dict(t0=0.2, t1=4.0, drums=False), dict(t0=4.0, t1=25.0, melody=True),
           dict(t0=25.0, t1=46.0), dict(t0=46.0, t1=TW - 0.15, drums=False, minor=True),
           dict(t0=TW + 2.0, t1=65.0, melody=True)],
    drones=[dict(t0=46.2, dur=6.5, g=0.05), dict(t0=TW, dur=7.0, g=0.08)],
    fx=[("click", 5.0, 0.2), ("click", 6.0, 0.2), ("pop", 12.2, 0.25), ("ding", 14.0, 0.2),
        ("bubbles", 18.2, 0.15, dict(dd=6.5)), ("ding", 20.4, 0.25), ("gasp", 26.0, 0.2),
        ("pop", 28.0, 0.2), ("tick", 33.0, 0.2), ("ding", 34.0, 0.2), ("pop", 40.0, 0.2),
        ("pop", 41.6, 0.25), ("tick", 47.0, 0.2), ("ding", 50.2, 0.25), ("pop", TW + 0.6, 0.25)],
)

if __name__ == "__main__":
    E.main(cfg, "what_if_you_could_redesign_your_body")
