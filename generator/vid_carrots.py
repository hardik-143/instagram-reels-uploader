#!/usr/bin/env python3
"""What if you ate 10 carrots a day? Carotenemia.
Facts: one medium carrot ~4 mg beta-carotene; ~20-50 mg a day for a few weeks (about 10 carrots a day) can tint
skin; palms and soles first, also nose/forehead; eye whites stay white (unlike jaundice); harmless; fades over weeks
to months after cutting back; mango, pumpkin, squash, sweet potato also high (Cleveland Clinic, Carotenemia).
Body turns carotene into vitamin A, which helps eyes see in low light; extra carrots don't boost night vision unless
you lack vitamin A (Live Science). Carotenes are the orange pigments; carrots came from Afghanistan, purple and
yellow types spread by 900-1000 AD, orange first reported in the Netherlands in the 1700s (USDA ARS, carrot facts).
Twist: WWII Britain's carrot/night-vision story; the RAF's 'Cat's Eyes' nickname hid airborne radar (Smithsonian
Air & Space; Live Science). Trend: 'What happens if you eat too many carrots' TikTok 195K (120x, 2026-11-24) +
'what happens inside your body when you eat green chilli' Hindi IG 628K (170x, 2026-11-29); gajar halwa season."""
import math
import numpy as np
from PIL import Image
import engine as E
from engine import YEL, WHITE, OUTL, title, draw_char, comp, paste_c, ease_back, ease_out, clamp, text_sprite

TW = 60.0
ORANGE = (245, 130, 30)
_txt = {}
def label(txt, size=64, col=YEL):
    k = (txt, size, col)
    if k not in _txt: _txt[k] = text_sprite([(txt, col)], size, stroke=8)
    return _txt[k]

@E.sfx
def crunch(dd=0.35):
    t = E.tarr(dd)
    s = np.random.RandomState(3).uniform(-1, 1, len(t))
    return E.lp(s, 2) * np.exp(-t * 14) * 0.6

# ---------------------------------------------------------------- drawing helpers
def carrot(d, cx, cy, L, col=ORANGE, ang=0.0):
    """Carrot pointing down along ang (0 = straight down), leaves on top."""
    ca, sa = math.cos(ang), math.sin(ang)
    def P(x, y): return (cx + x * ca - y * sa, cy + x * sa + y * ca)
    w = L * 0.2
    body = [P(-w, -L * 0.45), P(w, -L * 0.45), P(w * 0.6, L * 0.05), P(0, L * 0.55), P(-w * 0.6, L * 0.05)]
    d.polygon(body, fill=col, outline=OUTL)
    d.line(body + [body[0]], fill=OUTL, width=max(3, int(L * 0.02)))
    for k in range(3):
        y = -L * 0.3 + k * L * 0.2
        d.line([P(-w * 0.7 + k * 8, y), P(-w * 0.2 + k * 8, y + 6)], fill=OUTL, width=max(2, int(L * 0.012)))
    for k, a in enumerate((-0.5, 0, 0.5)):
        x0, y0 = P(0, -L * 0.45)
        x1, y1 = P(math.sin(a) * L * 0.35, -L * 0.45 - math.cos(a) * L * 0.35)
        d.line([(x0, y0), (x1, y1)], fill=(60, 160, 60), width=max(5, int(L * 0.05)))
        d.ellipse([x1 - L * 0.05, y1 - L * 0.05, x1 + L * 0.05, y1 + L * 0.05], fill=(80, 190, 80))

_tint = {}
def kid_tinted(T, size, k, talk=0.0, look=(0, 0.15), state=1):
    """Kid head with skin shifted toward orange by k (0..1). Eye whites untouched."""
    spr = draw_char("kid", size, T, talk, E.blink_at(T, 0.5), look, state)
    if k <= 0.01: return spr
    a = np.asarray(spr).astype(np.float32)
    rgb = a[..., :3]
    skin = np.array([242, 194, 152], np.float32)
    dist = np.sqrt(((rgb - skin) ** 2).sum(-1))
    m = np.clip(1 - dist / 60, 0, 1)[..., None] * k
    target = np.array([248, 150, 60], np.float32)
    rgb[:] = rgb * (1 - m) + target * m
    return Image.fromarray(a.astype(np.uint8), "RGBA")

def put_kid(frame, sc, T, x, y, size, k, look=(0, 0.15), state=1):
    lt = T - sc["s"]
    p = ease_back(clamp((lt - 0.15) / 0.55))
    talk = E.talk_amt(sc, T)
    bob = 8 * math.sin(T * 3.2) + (6 * math.sin(T * 20) if talk > 0 else 0)
    spr = kid_tinted(T, size, k, talk, look, state)
    comp(frame, spr, x - size / 2, y + 640 * (1 - p) + bob - size / 2)

def palm(d, cx, cy, s, col):
    d.rounded_rectangle([cx - 70 * s, cy - 40 * s, cx + 70 * s, cy + 110 * s], int(50 * s), fill=col, outline=OUTL,
                        width=5)
    for i, (dx, h) in enumerate(((-52, 120), (-18, 140), (16, 135), (50, 110))):
        d.rounded_rectangle([cx + (dx - 15) * s, cy - (h + 10) * s, cx + (dx + 15) * s, cy - 20 * s], int(15 * s),
                            fill=col, outline=OUTL, width=5)
    d.rounded_rectangle([cx - 115 * s, cy - 10 * s, cx - 60 * s, cy + 30 * s], int(20 * s), fill=col, outline=OUTL,
                        width=5)

def mix(c1, c2, k):
    return tuple(int(a + (b - a) * k) for a, b in zip(c1, c2))

SKIN, ORSKIN = (242, 194, 152), (248, 150, 60)

# ---------------------------------------------------------------- scene props
def p_one(frame, d, T, sc):
    lt = T - sc["s"]
    p = ease_back(clamp(lt / 0.5))
    carrot(d, 790, 1080, 420 * p + 1, ang=0.25)
    put_kid(frame, sc, T, 340, 1080, 380, 0, look=(0.5, 0.1))
    if lt > 2.6:
        s = label("~4 MG BETA-CAROTENE", 58)
        comp(frame, s, 540 - s.width / 2, 400)

def eye(d, cx, cy, r, open_=1.0):
    d.ellipse([cx - r * 1.6, cy - r * open_, cx + r * 1.6, cy + r * open_], fill=(255, 255, 255), outline=OUTL, width=7)
    rr = min(r * 0.75, r * open_)
    d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(90, 60, 40))
    d.ellipse([cx - rr * 0.45, cy - rr * 0.45, cx + rr * 0.45, cy + rr * 0.45], fill=(10, 10, 10))
    d.ellipse([cx - rr * 0.3 + rr * 0.3, cy - rr * 0.6, cx + rr * 0.1 + rr * 0.3, cy - rr * 0.2], fill=WHITE)

def p_vita(frame, d, T, sc):
    lt = T - sc["s"]
    p = ease_back(clamp(lt / 0.5))
    eye(d, 540, 1020, 130 * p + 1)
    # carrot -> 'A' arrow
    carrot(d, 200, 740, 200, ang=0.4)
    if lt > 1.0:
        s = label("VITAMIN A", 72)
        comp(frame, s, 540 - s.width / 2, 400)
    # dim light rays toward the eye
    for i in range(4):
        ph = (lt * 0.6 + i / 4) % 1.0
        x = 930 - ph * 230; y = 780 + ph * 180
        d.line([(x, y), (x + 40, y - 30)], fill=(255, 240, 150), width=8)

def p_ten(frame, d, T, sc):
    lt = T - sc["s"]
    for i in range(10):
        p = ease_back(clamp((lt - 0.4 - i * 0.18) / 0.4))
        if p <= 0: continue
        x = 140 + (i % 5) * 200; y = 1000 + (i // 5) * 230 - (i % 2) * 20
        if i >= 5: y = 1060 + 0 * 230; x = 140 + (i - 5) * 200
        if i < 5: y = 830
        carrot(d, x, y, 200 * p + 1, ang=0.2 * math.sin(i))
    if lt > 2.2:
        s = label("FOR A FEW WEEKS", 62)
        comp(frame, s, 540 - s.width / 2, 400)

def skin_k(T, t0, t1, k0=0.0, k1=0.75):
    return k0 + (k1 - k0) * ease_out(clamp((T - t0) / (t1 - t0)))

def p_skin(frame, d, T, sc):
    k = skin_k(T, 25.5, 30.0)
    palm(d, 250, 1110, 1.0, mix(SKIN, ORSKIN, k))
    palm(d, 830, 1110, 1.0, mix(SKIN, ORSKIN, k))
    put_kid(frame, sc, T, 540, 960, 360, k * 0.6, look=(0, 0.3))

def p_name(frame, d, T, sc):
    lt = T - sc["s"]
    put_kid(frame, sc, T, 540, 1040, 520, 0.75, look=(0, 0))
    if lt > 3.0:
        s = label("EYE WHITES: STILL WHITE", 58, WHITE)
        comp(frame, s, 540 - s.width / 2, 400)

def p_fade(frame, d, T, sc):
    k = skin_k(T, 41.0, 45.0, 0.75, 0.15)
    put_kid(frame, sc, T, 300, 1080, 360, k, look=(0.5, 0))

def mango(d, cx, cy, r):
    d.ellipse([cx - r * 0.8, cy - r, cx + r * 0.8, cy + r], fill=(255, 190, 40), outline=OUTL, width=5)
    d.ellipse([cx - r * 0.45, cy - r * 0.6, cx - r * 0.1, cy - r * 0.1], fill=(255, 225, 120))
    d.line([(cx, cy - r), (cx + 10, cy - r - 30)], fill=(90, 70, 40), width=8)
    d.ellipse([cx + 5, cy - r - 45, cx + 70, cy - r - 15], fill=(70, 170, 70), outline=OUTL, width=3)

def pumpkin(d, cx, cy, r):
    for dx in (-0.55, 0.55, 0):
        d.ellipse([cx + dx * r - r * 0.6, cy - r * 0.75, cx + dx * r + r * 0.6, cy + r * 0.75], fill=(240, 130, 30),
                  outline=OUTL, width=5)
    d.rectangle([cx - 10, cy - r * 0.95, cx + 10, cy - r * 0.7], fill=(90, 120, 50), outline=OUTL, width=3)

def sweet_potato(d, cx, cy, r):
    d.ellipse([cx - r * 1.2, cy - r * 0.55, cx + r * 1.2, cy + r * 0.55], fill=(170, 80, 90), outline=OUTL, width=5)
    d.chord([cx - r * 1.2, cy - r * 0.55, cx + r * 1.2, cy + r * 0.55], 100, 260, fill=(250, 150, 60))
    d.ellipse([cx - r * 1.2, cy - r * 0.55, cx + r * 1.2, cy + r * 0.55], outline=OUTL, width=5)

def p_others(frame, d, T, sc):
    lt = T - sc["s"]
    items = [(mango, 220, 1060, 110), (pumpkin, 540, 1100, 140), (sweet_potato, 860, 1080, 100)]
    for i, (fn, x, y, r) in enumerate(items):
        p = ease_back(clamp((lt - 0.3 - i * 0.6) / 0.45))
        if p > 0: fn(d, x, y, r * p + 1)
    if lt > 2.5:
        s = label("ALL ORANGE INSIDE", 62)
        comp(frame, s, 540 - s.width / 2, 400)

def p_purple(frame, d, T, sc):
    lt = T - sc["s"]
    cols = [(120, 40, 140), (250, 210, 50), (120, 40, 140), (250, 210, 50)]
    for i, c in enumerate(cols):
        p = ease_back(clamp((lt - 0.3 - i * 0.25) / 0.45))
        if p > 0: carrot(d, 220 + i * 210, 1060, 300 * p + 1, col=c, ang=0.15 * (i - 1.5))
    if lt > 3.4:
        p = ease_back(clamp((lt - 3.4) / 0.45))
        carrot(d, 900, 800, 160 * p + 1, ang=0.5)
        s = label("ORANGE? 1700s!", 56, ORANGE)
        comp(frame, s, 540 - s.width / 2, 515)
    if lt > 1.2:
        s = label("AFGHANISTAN", 66)
        comp(frame, s, 540 - s.width / 2, 400)

def plane(d, cx, cy, s):
    d.ellipse([cx - 160 * s, cy - 28 * s, cx + 160 * s, cy + 28 * s], fill=(110, 120, 110), outline=OUTL, width=5)
    d.polygon([(cx - 30 * s, cy), (cx + 40 * s, cy), (cx - 10 * s, cy + 130 * s), (cx - 70 * s, cy + 130 * s)],
              fill=(90, 100, 90), outline=OUTL)
    d.polygon([(cx - 30 * s, cy), (cx + 40 * s, cy), (cx - 10 * s, cy - 130 * s), (cx - 70 * s, cy - 130 * s)],
              fill=(90, 100, 90), outline=OUTL)
    d.polygon([(cx - 160 * s, cy), (cx - 130 * s, cy), (cx - 170 * s, cy - 60 * s), (cx - 195 * s, cy - 60 * s)],
              fill=(90, 100, 90), outline=OUTL)
    d.ellipse([cx + 60 * s, cy - 22 * s, cx + 110 * s, cy + 4 * s], fill=(170, 220, 250), outline=OUTL, width=3)

def p_twist(frame, d, T, sc):
    lt = T - sc["s"]
    x = 330 + 30 * math.sin(T * 1.2); y = 900 + 15 * math.sin(T * 2)
    # radar arcs from the nose
    for i in range(4):
        ph = (lt * 0.8 + i / 4) % 1.0
        r = 60 + ph * 420
        d.arc([x + 160 - r, y - r, x + 160 + r, y + r], -35, 35, fill=(120, 255, 140), width=8)
    plane(d, x, y, 1.0)
    if lt > 0.6:
        s = label("SECRET: RADAR", 66, (120, 255, 140))
        comp(frame, s, 540 - s.width / 2, 400)
    if lt > 2.0:
        carrot(d, 860, 1170, 180, ang=0.3)
        d.line([(780, 1090), (940, 1250)], fill=(230, 40, 40), width=14)
        d.line([(780, 1250), (940, 1090)], fill=(230, 40, 40), width=14)

S = [
    dict(id="intro", s=0.0, e=4.0),
    dict(id="one", s=4.0, e=11.0, bg="day", clock="1 CARROT", props=p_one,
         narr="One medium carrot has about 4 MG of BETA-CAROTENE, the stuff that makes it ORANGE.", n_at=4.2,
         say="Crunchy!", say_at=7.8, pitch=640),
    dict(id="vita", s=11.0, e=18.0, bg="night", clock="INSIDE YOU", props=p_vita,
         narr="Your body turns it into VITAMIN A, which helps your eyes see in DIM light.", n_at=11.2),
    dict(id="ten", s=18.0, e=25.0, bg="day", clock="10 CARROTS A DAY", props=p_ten,
         narr="Now eat about 10 CARROTS every day... for a few WEEKS.", n_at=18.2),
    dict(id="skin", s=25.0, e=32.0, bg="living", clock="WEEK 3", props=p_skin,
         narr="The extra carotene builds up in your SKIN. PALMS and SOLES turn yellow-orange FIRST.",
         n_at=25.2),
    dict(id="name", s=32.0, e=39.0, bg="living", clock="CAROTENEMIA", props=p_name,
         narr="It's called CAROTENEMIA. Your NOSE and FOREHEAD can tint too.", n_at=32.2),
    dict(id="fade", s=39.0, e=46.0, bg="office", clock="HARMLESS", char="uncle", state="hat",
         pos=(790, 1080, 340), props=p_fade, look=(-0.5, 0.1),
         narr="Doctors say it's HARMLESS. Cut back and it fades in WEEKS to MONTHS.", n_at=39.2,
         say="Relax, beta. Just eat LESS.", say_at=42.4, pitch=300),
    dict(id="others", s=46.0, e=53.0, bg="day", clock="NOT JUST CARROTS", props=p_others,
         narr="MANGO, PUMPKIN and SWEET POTATO are packed with it too.", n_at=46.2),
    dict(id="purple", s=53.0, e=TW, bg="day", clock="FIRST CARROTS", props=p_purple,
         narr="Fun fact: the first carrots came from AFGHANISTAN, and they were PURPLE and YELLOW.",
         n_at=53.2),
    dict(id="twist", s=TW, e=67.5, bg="night", clock="WWII", props=p_twist, twist=True,
         narr="Twist: carrots WON'T give you night vision. In WWII, Britain spread that story to hide RADAR!",
         n_at=TW + 0.4),
    dict(id="outro", s=67.5, e=72.5),
]

def intro_extra(frame, d, T):
    if T >= 1.9:
        p = ease_back((T - 1.9) / 0.4)
        carrot(d, 540, 1420, 300 * p + 1, ang=0.3)

cfg = dict(
    total=72.5, scenes=S,
    intro=dict(lines=[
        (title([("WHAT IF", YEL)], 220), 560, 0.2, "pop"),
        (title([("YOU ATE", WHITE)], 150), 770, 0.75, "right"),
        (title([("10 CARROTS", WHITE)], 140), 915, 1.05, "left"),
        (title([("A DAY?", YEL)], 140), 1070, 1.5, "pop"),
    ], extra=intro_extra),
    outro=dict(lines=[(title([("Would ", WHITE), ("YOU", YEL), (" turn", WHITE)], 100), 470, 0.15),
                      (title([("orange for this?", YEL)], 100), 600, 0.45)],
               row=[("kid", 1), ("cow", 1), ("uncle", 1), ("samosa", 1), ("chai", 1)],
               note=text_sprite([("Enjoy carrots, a normal amount is plenty!", WHITE)], 42, stroke=6)),
    music=[dict(t0=0.2, t1=4.0, drums=False), dict(t0=4.0, t1=32.0), dict(t0=32.0, t1=TW - 0.15, melody=True),
           dict(t0=67.5, t1=72.5, melody=True)],
    fx=[("crunch", 7.9, 0.8), ("crunch", 8.3, 0.7), ("ding", 12.2, 0.3),
        ("crunch", 19.0, 0.6), ("crunch", 19.6, 0.6), ("crunch", 20.2, 0.6), ("gasp", 27.5, 0.5),
        ("pop", 46.4, 0.4), ("pop", 47.0, 0.4), ("pop", 47.6, 0.4),
        ("rumble", TW + 0.2, 0.4, dict(dd=6.0))],
)

if __name__ == "__main__":
    E.main(cfg, "what_if_you_ate_10_carrots_a_day")
