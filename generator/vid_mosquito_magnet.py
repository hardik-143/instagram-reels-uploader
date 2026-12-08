#!/usr/bin/env python3
"""What if you were a mosquito magnet? Why mosquitoes bite some people more.
Facts: only female mosquitoes bite, most need a blood meal to make eggs (CDC, About Mosquito Bites);
females smell CO2 from more than 30 m away (EarthSky on Current Biology 2019, Univ. of Washington);
they also track body heat (Rockefeller University 2022 news release);
Rockefeller study, Cell, Oct 2022: people wore nylon stockings on their forearms 6 hours a day, Aedes aegypti
chose between pairs for 3 years; Subject 33 ~100x more attractive than the least attractive; magnets make far more
carboxylic acids in sebum (skin oil); attractiveness stayed stable over years; diet/soap changes didn't seem to matter
(Rockefeller release; Scientific American). Aedes aegypti spreads dengue and bites by day (WHO dengue fact sheet).
Trend: 'Why do mosquitoes only bite you?' Hindi IG 2.9M (485x, 2026-12-04) + English IG 3.4M (178x, 2026-11-29)."""
import math
import numpy as np
from PIL import Image
import engine as E
from engine import YEL, WHITE, OUTL, title, draw_char, comp, paste_c, ease_back, ease_out, clamp, text_sprite

TW = 60.0
RED = (220, 50, 60)
_txt = {}
def label(txt, size=64, col=YEL):
    k = (txt, size, col)
    if k not in _txt: _txt[k] = text_sprite([(txt, col)], size, stroke=8)
    return _txt[k]

@E.sfx
def buzz(dd=2.5, f0=560):
    t = E.tarr(dd); f = f0 + 40 * np.sin(2 * np.pi * 3 * t)
    s = np.sign(np.sin(E.osc(f))) * 0.25 + np.sin(E.osc(f * 2)) * 0.1
    return E.lp(s, 4) * np.minimum(1, t / 0.2) * np.minimum(1, (dd - t) / 0.4) * 0.35

def mosq(frame, x, y, size, T, seed=0.0, look=(0, 0), state=1):
    comp(frame, draw_char("mosquito", size, T, 0, E.blink_at(T, seed), look, state), x - size / 2, y - size / 2)

def swarm(frame, T, tx, ty, n=5, r=150, size=120, seed=0.0, k=1.0):
    """n mosquitoes circling a target point; k=0 far away (top), 1 = around target."""
    for i in range(n):
        a = T * (1.6 + 0.2 * i) + i * 2 * math.pi / n + seed
        x = tx + r * math.cos(a)
        y = ty + r * 0.6 * math.sin(a * 1.3)
        sx, sy = 540 + (i - n / 2) * 160, 380
        mosq(frame, sx + (x - sx) * k, sy + (y - sy) * k, size, T, i * 0.17)

# ---------- props ----------
def p_room(frame, d, T, sc):
    lt = T - sc["s"]
    # two heads: friend (uncle) on the left, YOU (kid) on the right
    comp(frame, draw_char("uncle", 300, T, 0, E.blink_at(T, 0.1), (0.3, 0.1), 1), 230 - 150, 1080 - 150)
    k = ease_out(clamp(lt / 2.0))
    swarm(frame, T, 760, 1000, n=5, r=190, size=110, k=k)
    zz = label("zzz", 54, WHITE)
    comp(frame, zz, 260, 880 - 10 * math.sin(T * 2))

def you_pos(T):
    return (760, 1100, 340)

def p_eggs(frame, d, T, sc):
    lt = T - sc["s"]
    for i in range(7):
        p = ease_back(clamp((lt - 1.5 - i * 0.15) / 0.4))
        if p <= 0: continue
        x = 300 + i * 80; y = 1260 + 12 * math.sin(i)
        r = 22 * p
        d.ellipse([x - r * 0.7, y - r, x + r * 0.7, y + r], fill=(250, 245, 230), outline=OUTL, width=4)
    if lt > 1.0:
        s = label("FEMALE", 70, (255, 120, 170))
        comp(frame, s, 540 - s.width / 2, 400)
    if lt > 3.0:
        s = label("MALES: NECTAR ONLY", 50, WHITE)
        comp(frame, s, 540 - s.width / 2, 490)

_co2 = []
def co2_spr():
    if not _co2: _co2.append(text_sprite([("CO2", (60, 70, 100))], 36, stroke=0))
    return _co2[0]

def p_breath(frame, d, T, sc):
    lt = T - sc["s"]
    # CO2 puffs drifting from the kid (left) toward a far mosquito (right)
    for i in range(6):
        ph = (lt * 0.35 + i / 6) % 1.0
        x = 380 + ph * 520; y = 1020 - 120 * math.sin(ph * math.pi) + 10 * math.sin(T * 3 + i)
        r = 30 + 40 * ph
        d.ellipse([x - r, y - r * 0.7, x + r, y + r * 0.7], fill=(200, 215, 235), outline=OUTL, width=4)

    if lt > 0.8:
        s = label("CO2", 70, WHITE)
        comp(frame, s, 560 - s.width / 2, 760)
    mosq(frame, 940, 760 + 15 * math.sin(T * 5), 130, T, 0.3, (-0.6, 0.2))
    # distance arrow line
    if lt > 2.5:
        d.line([(300, 1220), (940, 1220)], fill=WHITE, width=8)
        d.polygon([(940, 1202), (975, 1220), (940, 1238)], fill=WHITE)
        d.polygon([(300, 1202), (265, 1220), (300, 1238)], fill=WHITE)
        s = label("30+ METRES", 60)
        comp(frame, s, 620 - s.width / 2, 400)

_gl = {}
def glow(frame, x, y, r, col=(255, 120, 60), s=0.8):
    k = (int(r), col, round(s, 2))
    if k not in _gl:
        R = max(2, int(r))
        yy, xx = np.mgrid[-R:R + 1, -R:R + 1]
        q = np.clip(1 - np.sqrt(xx ** 2 + yy ** 2) / R, 0, 1) ** 1.5
        arr = np.zeros((2 * R + 1, 2 * R + 1, 4), np.uint8)
        arr[..., 0], arr[..., 1], arr[..., 2] = col
        arr[..., 3] = (q * 255 * s).astype(np.uint8)
        _gl[k] = Image.fromarray(arr, "RGBA")
    g = _gl[k]
    frame.alpha_composite(g, (int(x - g.width / 2), int(y - g.height / 2)))

def p_heat(frame, d, T, sc):
    lt = T - sc["s"]
    pulse = 0.55 + 0.15 * math.sin(T * 4)
    glow(frame, 540, 1080, 360, (255, 110, 50), pulse)
    k = ease_out(clamp(lt / 2.5))
    swarm(frame, T, 540, 1000, n=3, r=300, size=110, k=k, seed=1.0)

def stocking(d, x, y, L, col=(235, 200, 170), ang=0.0):
    ca, sa = math.cos(ang), math.sin(ang)
    pts = []
    for (px, py) in [(-L / 2, -40), (L / 2 - 60, -40), (L / 2, -10), (L / 2, 40), (-L / 2, 40)]:
        pts.append((x + px * ca - py * sa, y + px * sa + py * ca))
    d.polygon(pts, fill=col, outline=OUTL)
    d.line(pts + [pts[0]], fill=OUTL, width=5)
    # knit lines
    for i in range(1, 6):
        u = -L / 2 + i * L / 7
        a = (x + u * ca + 40 * sa, y + u * sa - 40 * ca)
        b = (x + u * ca - 40 * sa, y + u * sa + 40 * ca)
        d.line([a, b], fill=(200, 160, 130), width=3)

def p_stock(frame, d, T, sc):
    lt = T - sc["s"]
    for i in range(3):
        p = ease_back(clamp((lt - 0.4 - i * 0.3) / 0.5))
        if p <= 0: continue
        stocking(d, 300 + i * 0, 1000 + i * 110, 300 * p + 1, ang=-0.05)
    if lt > 2.2:
        s = label("6 HOURS A DAY", 62)
        comp(frame, s, 540 - s.width / 2, 400)

def p_contest(frame, d, T, sc):
    lt = T - sc["s"]
    # a box with two stocking samples, mosquitoes go to the left one
    d.rounded_rectangle([110, 820, 970, 1230], 30, fill=(240, 246, 255), outline=OUTL, width=6)
    stocking(d, 300, 1150, 240)
    stocking(d, 780, 1150, 240, col=(210, 210, 225))
    sa, sb = label("A", 56, OUTL), label("B", 56, OUTL)
    comp(frame, sa, 300 - sa.width / 2, 1050); comp(frame, sb, 780 - sb.width / 2, 1050)
    k = ease_out(clamp((lt - 1.0) / 2.5))
    for i in range(5):
        a = T * 2.2 + i * 1.3
        x0, y0 = 540 + 120 * math.cos(a), 920 + 40 * math.sin(a)
        x1, y1 = 300 + 110 * math.cos(a), 970 + 50 * math.sin(a * 1.4)
        mosq(frame, x0 + (x1 - x0) * k, y0 + (y1 - y0) * k, 90, T, i * 0.13)
    if lt > 3.0:
        s = label("3 YEARS", 70)
        comp(frame, s, 540 - s.width / 2, 400)

def p_bars(frame, d, T, sc):
    lt = T - sc["s"]
    base = 1150
    g = ease_out(clamp((lt - 0.6) / 2.5))
    # least attractive: tiny bar; subject 33: 100x taller (log not needed, just tall)
    d.line([(150, base), (930, base)], fill=WHITE, width=6)
    d.rectangle([230, base - 8 * g - 2, 390, base], fill=(150, 160, 180), outline=OUTL, width=4)
    h = 520 * g
    d.rectangle([640, base - h, 800, base], fill=RED, outline=OUTL, width=5)
    s1, s2 = label("LEAST", 48, WHITE), label("NO. 33", 52, YEL)
    comp(frame, s1, 310 - s1.width / 2, base + 14); comp(frame, s2, 720 - s2.width / 2, base + 14)
    if g > 0.6:
        mosq(frame, 720 + 60 * math.sin(T * 3), base - h - 70, 110, T, 0.4)
        mosq(frame, 640 + 50 * math.cos(T * 2.6), base - h - 20, 90, T, 0.7)
    if lt > 2.6:
        s = label("~100x", 90)
        comp(frame, s, 310 - s.width / 2, 820)

def molecule(d, cx, cy, r, T):
    pts = []
    for i in range(6):
        a = i * math.pi / 3 + T * 0.4
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.line(pts + [pts[0]], fill=OUTL, width=8)
    for i, (x, y) in enumerate(pts):
        col = (230, 60, 60) if i % 3 == 0 else (60, 60, 70)
        d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=col, outline=OUTL, width=3)
    # COOH tail
    x, y = pts[0]
    d.line([(x, y), (x + 70, y - 40)], fill=OUTL, width=8)
    d.ellipse([x + 52, y - 60, x + 92, y - 20], fill=(230, 60, 60), outline=OUTL, width=3)

def p_acid(frame, d, T, sc):
    lt = T - sc["s"]
    glow(frame, 540, 1060, 330, (255, 220, 120), 0.45)
    p = ease_back(clamp(lt / 0.6))
    molecule(d, 540, 1060, 130 * p + 1, T)
    for i, (mx, my) in enumerate([(190, 1210), (880, 1210), (880, 820)]):
        p2 = ease_back(clamp((lt - 1.0 - i * 0.3) / 0.5))
        if p2 > 0: molecule(d, mx, my, 50 * p2 + 1, T + i)
    if lt > 1.5:
        s = label("SKIN OIL ACIDS", 64)
        comp(frame, s, 540 - s.width / 2, 400)

def p_twist(frame, d, T, sc):
    lt = T - sc["s"]
    # crossed-out sugar cube on the left
    x, y = 250, 1000
    d.rounded_rectangle([x - 70, y - 70, x + 70, y + 70], 14, fill=(250, 250, 255), outline=OUTL, width=5)
    for i in range(3):
        for j in range(3):
            d.ellipse([x - 45 + i * 40, y - 45 + j * 40, x - 35 + i * 40, y - 35 + j * 40], fill=(210, 215, 230))
    if lt > 1.5:
        d.line([(x - 100, y - 100), (x + 100, y + 100)], fill=RED, width=16)
        d.line([(x - 100, y + 100), (x + 100, y - 100)], fill=RED, width=16)
    swarm(frame, T, 680, 960, n=4, r=200, size=100, k=1.0, seed=2.0)

S = [
    dict(id="intro", s=0.0, e=4.0),
    dict(id="room", s=4.0, e=11.0, bg="bedroom", clock="ONE ROOM, TWO PEOPLE", char="kid", pos=you_pos,
         props=p_room, look=(-0.2, -0.3),
         narr="Two friends, one room. Every mosquito goes for YOU. Why?", n_at=4.2,
         say="Why always ME?!", say_at=7.4, pitch=640),
    dict(id="female", s=11.0, e=18.0, bg="night", clock="ONLY HALF OF THEM", char="mosquito", pos=(540, 1000, 420),
         props=p_eggs, look=(0, 0.3),
         narr="Only FEMALE mosquitoes bite. They need your blood to make EGGS.", n_at=11.2),
    dict(id="breath", s=18.0, e=25.0, bg="day", clock="CLUE 1: BREATH", char="kid", pos=(260, 1040, 300),
         props=p_breath, look=(0.6, 0),
         narr="Clue one: your BREATH. They can smell its CO2 from over 30 METRES away.", n_at=18.2),
    dict(id="heat", s=25.0, e=32.0, bg="night", clock="CLUE 2: HEAT", char="kid", pos=(540, 1080, 380),
         props=p_heat, look=(0, -0.3),
         narr="Closer in, they track your body HEAT too. But EVERYONE breathes and is warm...", n_at=25.2,
         say="So why ME?", say_at=28.8, pitch=640),
    dict(id="stock", s=32.0, e=39.0, bg="office", clock="THE EXPERIMENT", char="uncle", state="hat",
         pos=(780, 1080, 320), props=p_stock, look=(-0.5, 0.1),
         narr="So scientists had people wear NYLON STOCKINGS on their arms, 6 HOURS a day.", n_at=32.2,
         say="For SCIENCE!", say_at=35.2, pitch=300),
    dict(id="contest", s=39.0, e=46.0, bg="office", clock="SNIFF TEST",
         props=p_contest,
         narr="Then DENGUE mosquitoes chose between pairs of stockings. For 3 YEARS.", n_at=39.2),
    dict(id="bars", s=46.0, e=53.0, bg="night", clock="SUBJECT 33",
         props=p_bars,
         narr="SUBJECT 33 was about 100x more attractive than the LEAST liked person!", n_at=46.2),
    dict(id="acid", s=53.0, e=TW, bg="night", clock="THE SECRET",
         props=p_acid,
         narr="The secret: CARBOXYLIC ACIDS in skin oil. Magnets made WAY more of them.", n_at=53.2),
    dict(id="twist", s=TW, e=67.5, bg="bedroom", clock="WAIT...", char="kid", state="puff", pos=(680, 1000, 320),
         props=p_twist, twist=True, look=(-0.3, 0),
         narr="Twist: it's NOT 'meetha khoon'. It's your SKIN SMELL, and magnets STAYED magnets for years!",
         n_at=TW + 0.4),
    dict(id="outro", s=67.5, e=72.5),
]

def intro_extra(frame, d, T):
    if T >= 1.9:
        p = ease_back((T - 1.9) / 0.4)
        x = 540 + 70 * math.sin(T * 4); y = 1400 + 30 * math.sin(T * 7)
        paste_c(frame, draw_char("mosquito", 300, T, 0, False, (0, 0), 1), x, y, p)

cfg = dict(
    total=72.5, scenes=S,
    intro=dict(lines=[
        (title([("WHAT IF", YEL)], 220), 560, 0.2, "pop"),
        (title([("YOU WERE A", WHITE)], 140), 770, 0.75, "right"),
        (title([("MOSQUITO", WHITE)], 150), 915, 1.05, "left"),
        (title([("MAGNET?", YEL)], 140), 1070, 1.5, "pop"),
    ], extra=intro_extra),
    outro=dict(lines=[(title([("Are ", WHITE), ("YOU", YEL), (" the", WHITE)], 100), 470, 0.15),
                      (title([("mosquito magnet?", YEL)], 100), 600, 0.45)],
               row=[("kid", 1), ("mosquito", 1), ("uncle", 1), ("cat", 1), ("dog", 1)],
               note=text_sprite([("Dengue mosquitoes bite by DAY: cover up!", WHITE)], 42, stroke=6)),
    music=[dict(t0=0.2, t1=4.0, drums=False), dict(t0=4.0, t1=32.0), dict(t0=32.0, t1=TW - 0.15, melody=True),
           dict(t0=67.5, t1=72.5, melody=True)],
    fx=[("buzz", 2.0, 0.7, dict(dd=2.0)), ("buzz", 4.5, 0.6, dict(dd=3.0)), ("buzz", 11.3, 0.5, dict(dd=2.0)),
        ("wind", 18.2, 0.3, dict(dd=5.0)), ("heartbeat", 25.2, 0.5, dict(dd=6.0, bpm=80)),
        ("buzz", 40.5, 0.6, dict(dd=4.0)), ("ding", 48.8, 0.4), ("bubbles", 53.4, 0.4, dict(dd=4.0)),
        ("buzz", TW + 1.0, 0.5, dict(dd=4.0))],
)

if __name__ == "__main__":
    E.main(cfg, "what_if_you_were_a_mosquito_magnet")
