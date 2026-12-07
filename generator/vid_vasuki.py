#!/usr/bin/env python3
"""What if a giant snake was born today? Vasuki indicus. Facts: 27 vertebrae from the Panandhro lignite mine, Kutch,
Gujarat, ~47 million years old (Middle Eocene); described by Debajit Datta + Sunil Bajpai, IIT Roorkee, Scientific
Reports, 18 Apr 2024; estimated 10.9-15.2 m long (EurekAlert release 1041395). Named after Vasuki, the mythical serpent
around Shiva's neck; vertebrae up to 111.4 mm wide (EurekAlert); likely a slow ambush predator like an anaconda
(EurekAlert; Smithsonian Magazine 2024). Titanoboa (Colombia, ~43 ft / ~13 m, 58-60 Mya) has slightly larger vertebrae
(Smithsonian). Warm climate ~28 C (82 F) (Smithsonian). Longest measured wild snake: Ibu Baron, reticulated python,
7.22 m, Sulawesi, measured Jan 2026 (Guinness World Records news, Feb 2026). Cricket ball circumference 22.4-22.9 cm
(MCC Law 4) = ~7 cm across. Twist: Sanajeh indicus, ~3.5 m snake, ~67 million years old, found coiled around titanosaur
eggs and a hatchling near Dholi Dungri, Gujarat (Wilson et al., PLoS Biology 2010; Scientific American)."""
import math
import numpy as np
from PIL import Image, ImageDraw
import engine as E
from engine import YEL, WHITE, OUTL, W, H, title, comp, ease_back, ease_out, clamp, text_sprite
from make_reel import grad, paste_c

GRN, GRN_D, GRN_L, BELLY = (96, 168, 84), (58, 116, 56), (140, 200, 110), (226, 214, 150)
BONE, BONE_D = (238, 226, 196), (196, 178, 140)

_txt = {}
def label(txt, size=56, col=WHITE):
    k = (txt, size, col)
    if k not in _txt: _txt[k] = text_sprite([(txt, col)], size, stroke=8)
    return _txt[k]

def top_label(frame, txt, y=380, col=YEL, size=68):
    l = label(txt, size, col); comp(frame, l, 540 - l.width / 2, y)

def lab_at(frame, txt, x, y, col=WHITE, size=52):
    l = label(txt, size, col); comp(frame, l, x - l.width / 2, y - l.height / 2)

# ---------------------------------------------------------------- snake character
def snake(B, T, talk=0.0, blink=False, look=(0, 0), state=1):
    """Coiled cartoon snake, head raised, facing the viewer."""
    S = 2 * B
    L = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    u = S / 200.0
    lw = lambda w: max(1, int(round(w * u)))
    def EL(b, fill, w=2.6):
        d.ellipse([v * u for v in b], fill=fill, outline=OUTL if w else None, width=lw(w) if w else 0)
    def LN(pts, w=2.6, fill=OUTL):
        d.line([(x * u, y * u) for x, y in pts], fill=fill, width=lw(w), joint="curve")
    sw = math.sin(T * 2.4) * 3
    # coils, bottom to top
    for (x0, y0, x1, y1) in ((22, 150, 178, 192), (36, 128, 164, 168), (52, 108, 148, 146)):
        EL((x0, y0, x1, y1), GRN)
        for k in range(5):
            sx = x0 + (x1 - x0) * (0.18 + 0.16 * k)
            EL((sx - 5, (y0 + y1) / 2 - 4, sx + 5, (y0 + y1) / 2 + 2), GRN_D, w=0)
    # tail tip
    LN([(176, 172), (190, 160), (194, 146)], 5, GRN)
    # neck
    nx = 100 + sw
    d.polygon([((nx - 20) * u, 70 * u), ((nx + 20) * u, 70 * u), (122 * u, 128 * u), (78 * u, 128 * u)], fill=GRN)
    LN([(nx - 20, 70), (78, 128)]); LN([(nx + 20, 70), (122, 128)])
    d.polygon([((nx - 9) * u, 76 * u), ((nx + 9) * u, 76 * u), (108 * u, 126 * u), (92 * u, 126 * u)], fill=BELLY)
    for k in range(4):
        yy = 84 + k * 11
        LN([(nx - 8 + k * 1.5, yy), (nx + 8 - k * 1.5, yy)], 1.4, (190, 176, 110))
    # head
    hx, hy = nx, 52
    EL((hx - 38, hy - 28, hx + 38, hy + 30), GRN)
    EL((hx - 22, hy - 24, hx - 6, hy - 14), GRN_L, w=0)
    # eyes
    for i, ex in enumerate((hx - 17, hx + 17)):
        ey = hy - 6
        if blink:
            d.arc([(ex - 9) * u, (ey - 6) * u, (ex + 9) * u, (ey + 6) * u], 200, 340, fill=OUTL, width=lw(2.4))
        else:
            EL((ex - 10, ey - 11, ex + 10, ey + 11), (250, 230, 90), 2.0)
            px = ex + look[0] * 3
            d.ellipse([(px - 2.6) * u, (ey - 8) * u, (px + 2.6) * u, (ey + 8) * u], fill=(20, 20, 20))
    # nostrils
    EL((hx - 6, hy + 10, hx - 2, hy + 13), OUTL, w=0); EL((hx + 2, hy + 10, hx + 6, hy + 13), OUTL, w=0)
    # mouth + tongue
    gap = 10 * talk
    if gap > 1:
        EL((hx - 14, hy + 16, hx + 14, hy + 18 + gap), (125, 28, 48), 1.8)
    else:
        d.arc([(hx - 16) * u, (hy + 8) * u, (hx + 16) * u, (hy + 22) * u], 20, 160, fill=OUTL, width=lw(2.2))
    if (T * 1.3) % 1.0 < 0.25 and talk < 0.1:
        LN([(hx, hy + 20), (hx, hy + 34)], 2.4, (220, 40, 60))
        LN([(hx, hy + 34), (hx - 5, hy + 40)], 2.0, (220, 40, 60)); LN([(hx, hy + 34), (hx + 5, hy + 40)], 2.0, (220, 40, 60))
    return L.reduce(2)

_draw_orig = E.draw_char
def draw_char(kind, B, T, talk=0.0, blink=False, look=(0, 0), state=1):
    if kind == "snake":
        return snake(B, T, talk, blink, look, state)
    return _draw_orig(kind, B, T, talk, blink, look, state)
E.draw_char = draw_char

def long_snake(d, x0, x1, y, th, T, grow=1.0, col=GRN):
    """Side-view wavy snake from x0 (tail) to x1 (head)."""
    xe = x0 + (x1 - x0) * grow
    if xe - x0 < 10: return
    pts = [(x, y + 18 * math.sin(x / 70 - T * 3)) for x in np.arange(x0, xe, 6)]
    d.line(pts, fill=OUTL, width=int(th + 10), joint="curve")
    d.line(pts, fill=col, width=int(th), joint="curve")
    for i in range(0, len(pts), 9):
        px, py = pts[i]
        d.ellipse([px - th * 0.18, py - th * 0.18, px + th * 0.18, py + th * 0.12], fill=GRN_D)
    hx, hy = pts[-1]
    d.ellipse([hx - th * 0.9, hy - th * 0.7, hx + th * 1.1, hy + th * 0.7], fill=col, outline=OUTL, width=5)
    d.ellipse([hx + th * 0.2, hy - th * 0.45, hx + th * 0.6, hy - th * 0.05], fill=(250, 230, 90), outline=OUTL, width=3)
    d.ellipse([hx + th * 0.36, hy - th * 0.4, hx + th * 0.46, hy - th * 0.1], fill=OUTL)

# ---------------------------------------------------------------- backgrounds
_bgc = {}
def swamp():
    if "sw" in _bgc: return _bgc["sw"]
    img = grad([(0, (255, 190, 120)), (0.55, (250, 225, 160)), (1, (250, 225, 160))], W, H); d = ImageDraw.Draw(img)
    d.ellipse([760, 560, 940, 740], fill=(255, 236, 170))
    d.polygon([(0, 1080), (260, 1000), (600, 1060), (1080, 990), (1080, H), (0, H)], fill=(110, 160, 90))
    d.rectangle([0, 1300, W, H], fill=(80, 140, 120))
    for k in range(6):
        y = 1360 + k * 90
        d.arc([100 + k * 50, y - 14, 420 + k * 50, y + 14], 200, 340, fill=(130, 190, 170), width=5)
    for x in (90, 990, 860):
        d.rectangle([x - 12, 760, x + 12, 1100], fill=(110, 80, 50), outline=OUTL)
        for a in range(-60, 61, 30):
            r = math.radians(a - 90)
            d.line([(x, 760), (x + 150 * math.cos(r), 760 + 150 * math.sin(r) + 40)], fill=(60, 130, 60), width=22)
    _bgc["sw"] = img
    return img

def road():
    if "rd" in _bgc: return _bgc["rd"]
    img = grad([(0, (110, 190, 240)), (0.6, (200, 230, 250)), (1, (200, 230, 250))], W, H); d = ImageDraw.Draw(img)
    d.rectangle([0, 1050, W, H], fill=(150, 200, 110))
    d.rectangle([0, 1180, W, 1360], fill=(80, 84, 92))
    for x in range(20, W, 160):
        d.rectangle([x, 1264, x + 80, 1276], fill=WHITE)
    _bgc["rd"] = img
    return img

def winter():
    if "wn" in _bgc: return _bgc["wn"]
    img = grad([(0, (30, 40, 90)), (0.6, (90, 110, 170)), (1, (120, 140, 190))], W, H); d = ImageDraw.Draw(img)
    d.ellipse([800, 480, 920, 600], fill=(240, 240, 220))
    d.polygon([(0, 1100), (400, 1040), (1080, 1100), (1080, H), (0, H)], fill=(170, 160, 140))
    d.rectangle([0, 1320, W, H], fill=(190, 180, 160))
    _bgc["wn"] = img
    return img

def bg_swamp(T): return swamp()
def bg_road(T): return road()
def bg_winter(T):
    img = winter().copy(); d = ImageDraw.Draw(img, "RGBA")
    for k in range(30):
        x = (k * 131 + 40 * math.sin(T * 0.8 + k)) % W
        y = 640 + (k * 37) % 400
        d.ellipse([x - 60, y - 14, x + 60, y + 14], fill=(230, 235, 255, 50))
    return img

# ---------------------------------------------------------------- props
def vertebra(d, cx, cy, s):
    d.polygon([(cx - 1.0 * s, cy - 0.1 * s), (cx - 0.45 * s, cy - 0.35 * s), (cx + 0.45 * s, cy - 0.35 * s),
               (cx + 1.0 * s, cy - 0.1 * s), (cx + 0.45 * s, cy + 0.15 * s), (cx - 0.45 * s, cy + 0.15 * s)],
              fill=BONE, outline=OUTL)
    d.line([(cx - 1.0 * s, cy - 0.1 * s), (cx - 0.45 * s, cy - 0.35 * s), (cx + 0.45 * s, cy - 0.35 * s),
            (cx + 1.0 * s, cy - 0.1 * s)], fill=OUTL, width=5)
    d.polygon([(cx - 0.15 * s, cy - 0.35 * s), (cx, cy - 0.85 * s), (cx + 0.15 * s, cy - 0.35 * s)], fill=BONE, outline=OUTL)
    d.ellipse([cx - 0.42 * s, cy - 0.15 * s, cx + 0.42 * s, cy + 0.55 * s], fill=BONE, outline=OUTL, width=5)
    d.ellipse([cx - 0.15 * s, cy + 0.05 * s, cx + 0.15 * s, cy + 0.3 * s], fill=BONE_D)

def dig_props(frame, d, T, sc):
    lt = T - sc["s"]
    for i in range(6):
        if lt > 0.6 + i * 0.35:
            vertebra(d, 150 + i * 156, 1260 + 18 * (i % 2), 62)
    if lt > 0.4: top_label(frame, "KUTCH, GUJARAT", 400, YEL, 90)
    if lt > 2.0: lab_at(frame, "27 BACKBONES", 540, 590, WHITE, 60)

def name_props(frame, d, T, sc):
    lt = T - sc["s"]
    if lt > 0.4: top_label(frame, "VASUKI INDICUS", 400, YEL, 92)
    if lt > 1.8: lab_at(frame, "IIT ROORKEE, 2024", 540, 590, WHITE, 58)

def ball(d, cx, cy, r):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(190, 30, 40), outline=OUTL, width=6)
    d.arc([cx - r * 0.6, cy - r, cx + r * 0.6, cy + r], 100, 260, fill=WHITE, width=5)
    d.arc([cx - r * 0.6, cy - r, cx + r * 0.6, cy + r], -80, 80, fill=WHITE, width=5)

def bone_props(frame, d, T, sc):
    lt = T - sc["s"]
    k = ease_back(clamp((lt - 0.4) / 0.4))
    if k > 0.05: vertebra(d, 330, 1000, 160 * k)
    k2 = ease_back(clamp((lt - 1.6) / 0.4))
    if k2 > 0.05: ball(d, 820, 1020, 82 * k2)
    if lt > 1.0: lab_at(frame, "~11 CM WIDE", 330, 1230, YEL, 58)
    if lt > 2.0: lab_at(frame, "~7 CM", 820, 1230, WHITE, 58)
    if lt > 0.3: top_label(frame, "ONE BACKBONE", 400, YEL, 92)

def bus(d, x, y, wd):
    h = wd * 0.26
    d.rounded_rectangle([x, y - h, x + wd, y], radius=24, fill=(220, 70, 60), outline=OUTL, width=6)
    for k in range(7):
        wx = x + 30 + k * (wd - 60) / 7
        d.rounded_rectangle([wx, y - h + 22, wx + (wd - 60) / 7 - 14, y - h * 0.5], radius=6, fill=(190, 230, 250), outline=OUTL, width=3)
    for wx in (x + wd * 0.18, x + wd * 0.8):
        d.ellipse([wx - 34, y - 34, wx + 34, y + 34], fill=(40, 40, 46), outline=OUTL, width=5)

def length_props(frame, d, T, sc):
    lt = T - sc["s"]
    bus(d, 150, 1250, 640)
    if lt > 0.2: lab_at(frame, "CITY BUS ~12 M", 470, 1300, WHITE, 50)
    g = ease_out(clamp((lt - 1.0) / 2.5))
    long_snake(d, 40, 1040, 960, 70, T, g)
    if lt > 3.4: lab_at(frame, "VASUKI: 11-15 M", 540, 820, YEL, 64)
    if lt > 0.3: top_label(frame, "HOW LONG?", 400, YEL, 100)

def record_props(frame, d, T, sc):
    lt = T - sc["s"]
    g1 = ease_out(clamp((lt - 0.4) / 1.4)); g2 = ease_out(clamp((lt - 2.2) / 1.8))
    if lt > 0.4: comp(frame, label("PYTHON TODAY: 7.22 M", 52, WHITE), 60, 820)
    long_snake(d, 60, 60 + 470, 960, 52, T, g1, (196, 160, 80))
    if lt > 2.2: comp(frame, label("VASUKI: UP TO 15 M", 52, YEL), 60, 1080)
    long_snake(d, 60, 1020, 1220, 72, T, g2)
    if lt > 0.3: top_label(frame, "LONGEST WILD SNAKE", 400, YEL, 80)

def rival_props(frame, d, T, sc):
    lt = T - sc["s"]
    if lt > 0.3: top_label(frame, "THE RIVAL", 400, YEL, 100)
    if lt > 1.2: lab_at(frame, "TITANOBOA, COLOMBIA", 540, 590, WHITE, 58)

def hunt_pos(T):
    lt = T - 46.0
    k = ease_out(clamp((lt - 2.0) / 0.6))
    return (540 + 240 * k, 1060 - 40 * k, 500)

def hunt_props(frame, d, T, sc):
    lt = T - sc["s"]
    if lt > 0.3: top_label(frame, "AMBUSH!", 400, YEL, 110)
    # reeds hiding it
    for k in range(9):
        x = 120 + k * 110
        sway = 10 * math.sin(T * 2 + k)
        d.line([(x, 1340), (x + sway, 1000 + (k % 3) * 40)], fill=(70, 130, 60), width=16)

def cold_props(frame, d, T, sc):
    lt = T - sc["s"]
    if lt > 0.3: top_label(frame, "COLD-BLOODED", 400, YEL, 96)
    if lt > 1.6: lab_at(frame, "ITS WORLD: ~28 °C", 540, 590, WHITE, 60)

def egg(d, cx, cy, r, crack=False):
    d.ellipse([cx - r, cy - r * 1.2, cx + r, cy + r * 1.1], fill=(240, 232, 210), outline=OUTL, width=6)
    if crack:
        d.line([(cx - r * 0.6, cy - r * 0.2), (cx - r * 0.2, cy + r * 0.1), (cx + r * 0.1, cy - r * 0.3), (cx + r * 0.5, cy)], fill=OUTL, width=5)

def twist_props(frame, d, T, sc):
    lt = T - sc["s"]
    for i, x in enumerate((300, 540, 780)):
        egg(d, x, 1060, 80, crack=(i == 1))
    # small snake curled around the eggs
    pts = [(200 + t, 1150 + 40 * math.sin(t / 60 + T * 2)) for t in range(0, 700, 8)]
    d.line(pts, fill=OUTL, width=46, joint="curve"); d.line(pts, fill=(150, 120, 70), width=36, joint="curve")
    hx, hy = pts[-1]
    d.ellipse([hx - 30, hy - 26, hx + 40, hy + 26], fill=(150, 120, 70), outline=OUTL, width=5)
    d.ellipse([hx + 8, hy - 16, hx + 24, hy], fill=(250, 230, 90), outline=OUTL, width=3)
    if lt > 0.3: top_label(frame, "SANAJEH INDICUS", 400, YEL, 88)
    if lt > 1.8: lab_at(frame, "~3.5 M, 67 MILLION YRS AGO", 540, 620, WHITE, 50)
    if lt > 3.2: lab_at(frame, "DINOSAUR EGGS!", 540, 720, YEL, 62)

TW = 60.0
S = [
    dict(id="intro", s=0.0, e=4.0),
    dict(id="dig", s=4.0, e=11.0, bg="digsite", clock="2024", props=dig_props, char="kid", pos=(540, 1030, 360),
         narr="In a KUTCH mine: 27 giant SNAKE backbones, 47 MILLION years old.", n_at=4.2,
         say="Whose bones are THESE?", say_at=7.6, pitch=440, bubble_y=790),
    dict(id="name", s=11.0, e=18.0, bg_fn=bg_swamp, clock="BORN TODAY", props=name_props, char="snake",
         pos=(540, 1120, 460), narr_y=1530,
         narr="Scientists named it VASUKI, after the serpent around SHIVA's neck.", n_at=11.2,
         say="Namaste! Call me VASUKI.", say_at=14.6, pitch=260, bubble_y=830),
    dict(id="bone", s=18.0, e=25.0, bg="digsite", clock="ITS BONES", props=bone_props,
         narr="Its biggest backbones are about 11 CM wide, bigger than a CRICKET ball.", n_at=18.2),
    dict(id="length", s=25.0, e=32.0, bg_fn=bg_road, clock="ON THE ROAD", props=length_props,
         narr="Its length? About 11 to 15 METRES. It could out-stretch a BUS!", n_at=25.2, narr_y=1560),
    dict(id="record", s=32.0, e=39.0, bg_fn=bg_road, clock="WORLD RECORD", props=record_props,
         narr="Longest measured wild snake today: a 7.22 m PYTHON. Vasuki: up to TWICE that.", n_at=32.2,
         narr_y=1560),
    dict(id="rival", s=39.0, e=46.0, bg_fn=bg_swamp, clock="SIZE BATTLE", props=rival_props, char="snake",
         pos=(540, 1120, 460), look=(-0.6, 0), narr_y=1530,
         narr="Its only rival: TITANOBOA, about 13 m, with slightly BIGGER bones.", n_at=39.2,
         say="Hmph. ALMOST the biggest.", say_at=42.6, pitch=260, bubble_y=830),
    dict(id="hunt", s=46.0, e=53.0, bg_fn=bg_swamp, clock="DINNER TIME", props=hunt_props, char="snake",
         pos=hunt_pos,
         narr="It was probably a slow AMBUSH hunter that SQUEEZED prey, like an ANACONDA.", n_at=46.2),
    dict(id="cold", s=53.0, e=TW, bg_fn=bg_winter, clock="DECEMBER", props=cold_props, char="snake", state=1,
         pos=(540, 1110, 440), narr_y=1560,
         narr="Born today? It's COLD-BLOODED, so a chilly winter would slow it right down.",
         n_at=53.2, say="Need... a BLANKET...", say_at=56.6, pitch=220, bubble_y=830),
    dict(id="twist", s=TW, e=67.5, bg="cretaceous", clock="PLOT TWIST", props=twist_props, twist=True,
         narr="Twist: Gujarat also had SANAJEH, a snake found coiled around DINOSAUR eggs!", n_at=TW + 0.2),
    dict(id="outro", s=67.5, e=72.5),
]

def intro_extra(frame, d, T):
    if T >= 1.9:
        p = min(ease_back((T - 1.9) / 0.4), 1.2)
        spr = snake(max(2, int(380 * p)), T, 0.0, False, (0, 0), 1)
        comp(frame, spr, 540 - spr.width / 2, 1420 - spr.height / 2 + 10 * math.sin(T * 2))

cfg = dict(
    total=72.5, scenes=S,
    intro=dict(lines=[
        (title([("WHAT IF", YEL)], 220), 560, 0.2, "pop"),
        (title([("A GIANT SNAKE", WHITE)], 120), 770, 0.75, "right"),
        (title([("WAS BORN ", WHITE), ("TODAY?", YEL)], 110), 915, 1.05, "left"),
    ], extra=intro_extra),
    outro=dict(lines=[(title([("Would ", WHITE), ("YOU", YEL), (" dare", WHITE)], 100), 470, 0.15),
                      (title([("meet Vasuki?", YEL)], 100), 600, 0.45)],
               row=[("kid", 1), ("snake", 1), ("trex", 1), ("uncle", "hat"), ("cow", 1)]),
    music=[dict(t0=0.2, t1=4.0, drums=False), dict(t0=4.0, t1=25.0, melody=True),
           dict(t0=25.0, t1=39.0), dict(t0=39.0, t1=53.0, minor=True), dict(t0=53.0, t1=TW - 0.15, drums=False),
           dict(t0=TW + 2.5, t1=72.5, melody=True)],
    drones=[dict(t0=46.0, dur=7.0, g=0.15)],
    fx=[("click", 4.8, 0.3), ("click", 5.5, 0.3), ("click", 6.2, 0.3), ("pop", 11.4, 0.3),
        ("pop", 18.6, 0.3), ("pop", 19.8, 0.3), ("rumble", 26.0, 0.3, dict(dd=2.5)),
        ("whoosh", 33.0, 0.3), ("whoosh", 34.5, 0.3), ("crash", 48.0, 0.3),
        ("wind", 53.2, 0.3, dict(dd=6.0)), ("crash", TW + 1.0, 0.2)],
)

if __name__ == "__main__":
    E.main(cfg, "what_if_a_giant_snake_was_born_today")
