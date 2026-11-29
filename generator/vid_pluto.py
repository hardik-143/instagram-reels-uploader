#!/usr/bin/env python3
"""What if you lived on Pluto? Facts (NASA Science 'Pluto: Facts', science.nasa.gov/dwarf-planets/pluto/facts; NASA NSSDC
Pluto fact sheet): average distance ~5.9 billion km, sunlight takes 5.5 hours; equatorial diameter ~2,377 km (India is
~3,214 km north to south, Govt of India 'Know India'); -226 to -240 C, average ~-232 C; plains of frozen nitrogen gas;
noon Sun 1/900 as bright as on Earth, like a moment near sunset on Earth; gravity ~6% of Earth's (NSSDC 0.063);
Charon about half Pluto's size, orbit 153 h = Pluto's day, so it neither rises nor sets; day ~153 hours; year 248
Earth years; discovered 18 Feb 1930 by Clyde Tombaugh (1930 + 248 = ~2178, arithmetic). Tenzing Montes: icy
mountains up to ~6.2 km, named after Tenzing Norgay (Wikipedia, names approved 2017); NASA: Pluto's mountains are big
blocks of water ice. Twist: New Horizons flew past on 14 Jul 2015 after a 9.5-year trip, carrying about an ounce of
Tombaugh's ashes (ABC News / GMA, 14 Jul 2015, capsule inscription)."""
import math
import numpy as np
from PIL import Image, ImageDraw
import engine as E
from engine import YEL, WHITE, OUTL, W, H, title, draw_char, comp, ease_back, ease_out, clamp, text_sprite

TW = 67.0
TAN, TAN_D, HEART = (214, 180, 140), (170, 130, 100), (250, 240, 225)
ICE = (200, 225, 245)

_txt = {}
def label(txt, size=56, col=WHITE):
    k = (txt, size, col)
    if k not in _txt: _txt[k] = text_sprite([(txt, col)], size, stroke=8)
    return _txt[k]

def top_label(frame, txt, y=380, col=YEL, size=68):
    l = label(txt, size, col)
    comp(frame, l, 540 - l.width / 2, y)

def at_label(frame, txt, x, y, col=WHITE, size=56):
    l = label(txt, size, col)
    comp(frame, l, x - l.width / 2, y - l.height / 2)

def pluto(frame, cx, cy, r, T, face=True):
    """Tan dwarf planet with its pale heart."""
    if r < 4: return
    S = int(r * 2.4)
    L = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    c = S / 2
    d.ellipse([c - r - 6, c - r - 6, c + r + 6, c + r + 6], fill=OUTL)
    d.ellipse([c - r, c - r, c + r, c + r], fill=TAN)
    for (dx, dy, k) in ((-0.6, -0.55, 0.14), (0.62, -0.4, 0.1), (-0.7, 0.35, 0.12)):
        rr = r * k; x, y = c + dx * r, c + dy * r
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=TAN_D)
    # heart (lower right)
    hx, hy, hs = c + r * 0.3, c + r * 0.42, r * 0.26
    d.ellipse([hx - hs * 1.05, hy - hs, hx, hy - hs * 0.05], fill=HEART)
    d.ellipse([hx - hs * 0.1, hy - hs, hx + hs * 0.95, hy - hs * 0.05], fill=HEART)
    d.polygon([(hx - hs * 1.0, hy - hs * 0.45), (hx + hs * 0.92, hy - hs * 0.45), (hx, hy + hs * 0.75)], fill=HEART)
    if face:
        ex = r * 0.3; ey = c - r * 0.12; er = r * 0.14
        for sx in (-1, 1):
            d.ellipse([c + sx * ex - er, ey - er * 1.1, c + sx * ex + er, ey + er * 1.1], fill=WHITE, outline=OUTL,
                      width=max(2, int(r * 0.03)))
            d.ellipse([c + sx * ex - er * 0.5, ey - er * 0.4, c + sx * ex + er * 0.3, ey + er * 0.6], fill=(25, 20, 30))
        d.arc([c - r * 0.22, c + r * 0.02, c + r * 0.12, c + r * 0.28], 20, 160, fill=OUTL, width=max(2, int(r * 0.05)))
    comp(frame, L, cx - S / 2, cy - S / 2)

def charon(d, cx, cy, r):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(165, 160, 160), outline=OUTL, width=6)
    d.ellipse([cx - r * 0.5, cy - r * 0.9, cx + r * 0.5, cy - r * 0.45], fill=(120, 80, 70))  # reddish pole cap
    for (dx, dy, k) in ((0.4, 0.2, 0.15), (-0.35, 0.4, 0.12)):
        rr = r * k
        d.ellipse([cx + dx * r - rr, cy + dy * r - rr, cx + dx * r + rr, cy + dy * r + rr], fill=(140, 136, 136))

def sun_disc(d, cx, cy, r, col=(255, 220, 110)):
    if r > 12:
        for k in range(12):
            a = k * math.pi / 6
            d.line([(cx + math.cos(a) * r * 1.1, cy + math.sin(a) * r * 1.1),
                    (cx + math.cos(a) * r * 1.35, cy + math.sin(a) * r * 1.35)], fill=col, width=8)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col, outline=OUTL, width=max(2, min(7, int(r / 3))))

# ---------------------------------------------------------------- backgrounds
_cache = {}
def ground(img, col=TAN):
    d = ImageDraw.Draw(img)
    d.rectangle([0, 1330, W, H], fill=col)
    rng = np.random.default_rng(11)
    for k in range(14):
        x = rng.uniform(0, W); y = rng.uniform(1380, 1900); r = rng.uniform(25, 80)
        d.ellipse([x - r, y - r * 0.35, x + r, y + r * 0.35], fill=HEART if k % 3 == 0 else TAN_D)
    d.line([(0, 1330), (W, 1330)], fill=OUTL, width=6)
    return img

def surf_bg(T):
    if "s" not in _cache:
        img = E.grad([(0, (4, 4, 16)), (0.75, (22, 26, 52)), (1, (60, 70, 110))], W, H).convert("RGBA")
        d = ImageDraw.Draw(img)
        rng = np.random.default_rng(3)
        for k in range(110):
            x = rng.uniform(0, W); y = rng.uniform(0, 1250); r = rng.uniform(1.5, 4)
            d.ellipse([x - r, y - r, x + r, y + r], fill=(230, 230, 255))
        # thin blue haze line on the horizon
        for k in range(5):
            d.line([(0, 1300 - k * 8), (W, 1300 - k * 8)], fill=(90, 130, 200), width=3)
        _cache["s"] = ground(img)
    return _cache["s"].copy()

def frozen_bg(T):
    if "f" not in _cache:
        img = surf_bg(0)
        d = ImageDraw.Draw(img)
        d.rectangle([0, 1330, W, H], fill=(236, 230, 222))
        for k in range(9):  # polygon cracks of the nitrogen plain
            x = 60 + k * 125
            d.line([(x, 1340), (x + 40, 1500), (x - 20, 1700), (x + 30, 1920)], fill=(200, 190, 180), width=5)
        d.line([(0, 1330), (W, 1330)], fill=OUTL, width=6)
        _cache["f"] = img
    return _cache["f"].copy()

# ---------------------------------------------------------------- props
def dist_props(frame, d, T, sc):
    lt = T - sc["s"]
    sun_disc(d, 150, 1000, 70)
    pluto(frame, 900, 1000, 70, T, face=True)
    p = clamp((lt - 0.6) / 4.5)
    x = 230 + (830 - 230) * p
    d.line([(230, 1000), (x, 1000)], fill=(255, 235, 150), width=8)
    d.ellipse([x - 14, 986, x + 14, 1014], fill=(255, 250, 200), outline=OUTL, width=3)
    hrs = 5.5 * p
    if lt > 0.6: at_label(frame, f"LIGHT TRAVEL: {hrs:.1f} HOURS", 540, 1150, WHITE, 56)
    if lt > 0.3: top_label(frame, "5.9 BILLION KM", 380, YEL, 100)

def size_props(frame, d, T, sc):
    lt = T - sc["s"]
    g1 = ease_out(clamp((lt - 0.4) / 1.4)); g2 = ease_out(clamp((lt - 2.4) / 1.4))
    x0 = 120
    full = 840
    w1 = full * 2377 / 3214
    d.rounded_rectangle([x0, 960, x0 + w1 * g1 + 10, 1040], radius=20, fill=TAN, outline=OUTL, width=6)
    d.rounded_rectangle([x0, 1160, x0 + full * g2 + 10, 1240], radius=20, fill=(255, 160, 60), outline=OUTL, width=6)
    if lt > 0.6: comp(frame, label("PLUTO: 2,377 KM WIDE", 54, WHITE), x0, 880)
    if lt > 2.5: comp(frame, label("INDIA, TOP TO BOTTOM: 3,214 KM", 50, WHITE), x0, 1080)
    if lt > 0.3: top_label(frame, "SMALLER THAN INDIA?!", 380, YEL, 84)

def therm(d, x, frac, col):
    d.rounded_rectangle([x - 40, 820, x + 40, 1180], radius=40, fill=WHITE, outline=OUTL, width=8)
    d.ellipse([x - 75, 1140, x + 75, 1290], fill=col, outline=OUTL, width=8)
    lvl = 1170 - 330 * frac
    d.rectangle([x - 20, lvl, x + 20, 1170], fill=col)

def cold_props(frame, d, T, sc):
    lt = T - sc["s"]
    g = ease_out(clamp((lt - 0.5) / 2.4))
    therm(d, 860, 1 - 0.95 * g, (90, 160, 240))
    for k in range(10):
        x = (k * 173) % 1000 + 40; y = 1400 + (k * 61) % 300
        s = 10 + 6 * math.sin(T * 4 + k)
        d.line([(x - s, y), (x + s, y)], fill=(150, 200, 255), width=3); d.line([(x, y - s), (x, y + s)], fill=(150, 200, 255), width=3)
    if lt > 0.4: top_label(frame, f"{-int(230 * g)} °C", 380, (150, 210, 255), 120)

def noon_props(frame, d, T, sc):
    lt = T - sc["s"]
    sun_disc(d, 780, 760, 10, (255, 245, 210))
    a = 0.5 + 0.5 * math.sin(T * 5)
    d.ellipse([780 - 26 - 6 * a, 760 - 26 - 6 * a, 780 + 26 + 6 * a, 760 + 26 + 6 * a], outline=(255, 245, 210), width=3)
    if lt > 1.0: at_label(frame, "THE SUN", 780, 850, WHITE, 44)
    if lt > 0.3: top_label(frame, "12:00 NOON", 380, YEL, 100)
    if lt > 2.0: at_label(frame, "900x DIMMER", 790, 980, (255, 200, 120), 64)

def grav_props(frame, d, T, sc):
    lt = T - sc["s"]
    # bathroom scale under the kid
    d.rounded_rectangle([680, 1250, 960, 1320], radius=18, fill=WHITE, outline=OUTL, width=6)
    g = ease_out(clamp((lt - 1.0) / 1.6))
    kg = 60 - (60 - 3.8) * g
    d.rounded_rectangle([745, 1262, 895, 1308], radius=8, fill=(40, 60, 50), outline=OUTL, width=3)
    l = label(f"{kg:.1f} KG", 34, (140, 255, 160)); comp(frame, l, 820 - l.width / 2, 1266)
    if lt > 0.3: top_label(frame, "GRAVITY: ABOUT 6%", 380, YEL, 84)

def grav_pos(T):
    lt = T - 32.0
    h = abs(math.sin(lt * 1.3)) * 420 if lt > 3.2 else 0
    return (820, 1130 - h, 260)

def charon_props(frame, d, T, sc):
    lt = T - sc["s"]
    charon(d, 760, 700, 130)
    if lt > 1.2: at_label(frame, "CHARON", 760, 880, WHITE, 52)
    # stars wheel past, Charon stays put
    for k in range(14):
        a = k * 0.45 + lt * 0.35
        x = 540 + math.cos(a) * 520; y = 700 + math.sin(a) * 300
        if y < 1250: d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(255, 255, 200))
    if lt > 0.3: top_label(frame, "NEVER RISES. NEVER SETS.", 380, YEL, 72)

def cal_props(frame, d, T, sc):
    lt = T - sc["s"]
    g1 = ease_out(clamp((lt - 0.5) / 1.8)); g2 = ease_out(clamp((lt - 2.4) / 1.8))
    x0 = 120
    d.rounded_rectangle([x0, 960, x0 + 300 * g1 + 10, 1030], radius=20, fill=(120, 200, 255), outline=OUTL, width=6)
    d.rounded_rectangle([x0, 1150, x0 + 840 * g2 + 10, 1220], radius=20, fill=(255, 160, 60), outline=OUTL, width=6)
    if lt > 0.6: comp(frame, label("1 DAY: 153 HOURS", 54, WHITE), x0, 880)
    if lt > 2.5: comp(frame, label("1 YEAR: 248 EARTH YEARS", 54, WHITE), x0, 1070)
    if lt > 0.3: top_label(frame, "PLUTO CALENDAR", 380, YEL, 96)

def mount_props(frame, d, T, sc):
    lt = T - sc["s"]
    g = ease_out(clamp((lt - 0.3) / 1.6))
    base = 1335
    for (x, w, h) in ((300, 260, 440), (620, 320, 600), (930, 240, 390)):
        hh = h * g
        d.polygon([(x - w, base), (x, base - hh), (x + w, base)], fill=ICE, outline=OUTL)
        d.line([(x - w, base), (x, base - hh), (x + w, base)], fill=OUTL, width=6)
        d.polygon([(x - w * 0.28, base - hh * 0.72), (x, base - hh), (x + w * 0.28, base - hh * 0.72)], fill=WHITE)
    if lt > 1.8: at_label(frame, "WATER ICE, ~6 KM TALL", 540, 600, WHITE, 56)
    if lt > 0.3: top_label(frame, "TENZING MONTES", 380, YEL, 96)

def find_props(frame, d, T, sc):
    lt = T - sc["s"]
    # telescope + 1930 photo plate
    d.rounded_rectangle([140, 820, 520, 1100], radius=16, fill=(30, 30, 40), outline=OUTL, width=6)
    rng = np.random.default_rng(5)
    for k in range(30):
        x = rng.uniform(160, 500); y = rng.uniform(840, 1080)
        d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=WHITE)
    blink = int(lt * 2) % 2 == 0
    px = 330 if blink else 352
    d.ellipse([px - 7, 950, px + 7, 964], fill=(255, 220, 120))
    if lt > 0.8: at_label(frame, "FOUND: 1930", 330, 1160, WHITE, 52)
    if lt > 3.0: at_label(frame, "FIRST LAP DONE: ~2178", 540, 1250, YEL, 58)
    if lt > 0.3: top_label(frame, "ONE LAP = 248 YEARS", 380, YEL, 84)

def probe(d, cx, cy, s=1.0):
    # New Horizons: triangular body + big dish
    d.polygon([(cx - 70 * s, cy + 40 * s), (cx + 70 * s, cy + 40 * s), (cx, cy - 50 * s)], fill=(220, 200, 140), outline=OUTL)
    d.line([(cx - 70 * s, cy + 40 * s), (cx + 70 * s, cy + 40 * s), (cx, cy - 50 * s), (cx - 70 * s, cy + 40 * s)], fill=OUTL, width=5)
    d.ellipse([cx - 90 * s, cy - 120 * s, cx + 90 * s, cy - 30 * s], fill=WHITE, outline=OUTL, width=6)
    d.ellipse([cx - 12 * s, cy - 88 * s, cx + 12 * s, cy - 64 * s], fill=(180, 180, 190), outline=OUTL, width=3)
    d.line([(cx + 70 * s, cy + 20 * s), (cx + 130 * s, cy + 60 * s)], fill=OUTL, width=8)

def twist_props(frame, d, T, sc):
    lt = T - sc["s"]
    pluto(frame, 760, 1100, 190, T, face=True)
    p = clamp((lt - 0.3) / 6.0)
    px = 160 + 360 * p; py = 820 + 60 * p
    probe(d, px, py, 1.0)
    if lt > 1.5:
        d.rounded_rectangle([px - 40, py + 60, px + 40, py + 100], radius=10, fill=(200, 200, 210), outline=OUTL, width=4)
    if lt > 2.0: at_label(frame, "ON BOARD: TOMBAUGH", 540, 620, WHITE, 60)
    if lt > 0.3: top_label(frame, "14 JULY 2015", 380, YEL, 100)

S = [
    dict(id="intro", s=0.0, e=4.0),
    dict(id="dist", s=4.0, e=11.0, bg="space", clock="HOW FAR?", props=dist_props,
         narr="Pluto is about 5.9 BILLION KM from the Sun. Sunlight takes 5.5 HOURS.",
         n_at=4.2, narr_y=1560),
    dict(id="size", s=11.0, e=18.0, bg="space", clock="HOW BIG?", props=size_props, char="kid", pos=(880, 1380, 190),
         look=(-0.5, -0.5),
         narr="It's only about 2,377 KM wide. INDIA is longer, top to bottom!", n_at=11.2, narr_y=1560,
         say="Pluto is SMALLER than India?", say_at=14.6, pitch=440),
    dict(id="cold", s=18.0, e=25.0, bg_fn=frozen_bg, clock="WEATHER", char="kid", state="puff",
         pos=(400, 1120, 380), props=cold_props, look=(0.6, -0.3),
         narr="Around MINUS 230 °C. Whole plains are FROZEN NITROGEN, the main gas in our air.", n_at=18.2, narr_y=1560,
         say="My chai is a ROCK!", say_at=21.6, pitch=440),
    dict(id="noon", s=25.0, e=32.0, bg_fn=surf_bg, clock="LUNCH TIME", char="uncle", state="hat",
         pos=(330, 1110, 380), props=noon_props, look=(0.6, -0.6),
         narr="At NOON the Sun is 900 TIMES dimmer. Like Earth around SUNSET.", n_at=25.2, narr_y=1560,
         say="Who switched off the SUN?", say_at=28.4, pitch=150),
    dict(id="grav", s=32.0, e=39.0, bg_fn=surf_bg, clock="WEIGH-IN", char="kid", pos=grav_pos,
         props=grav_props, look=(0, 0.3),
         narr="Gravity is about 6% of Earth's. 60 KG on Earth reads under 4 KG!", n_at=32.2, narr_y=1560,
         say="Watch me FLY!", say_at=35.4, pitch=460),
    dict(id="charon", s=39.0, e=46.0, bg_fn=surf_bg, clock="NIGHT SKY", char="kid", pos=(300, 1180, 320),
         props=charon_props, look=(0.6, -0.6),
         narr="Moon CHARON is half Pluto's size, and from one side it just HANGS there.", n_at=39.2, narr_y=1560,
         say="It's STUCK in the sky!", say_at=42.4, pitch=440),
    dict(id="cal", s=46.0, e=53.0, bg="space", clock="CALENDAR", char="kid", pos=(880, 1380, 190),
         props=cal_props, look=(-0.4, -0.5),
         narr="One day lasts about 153 HOURS. One year lasts 248 EARTH YEARS.", n_at=46.2, narr_y=1560,
         say="No BIRTHDAY. Ever.", say_at=49.6, pitch=440),
    dict(id="mount", s=53.0, e=60.0, bg_fn=surf_bg, clock="ADVENTURE", props=mount_props,
         narr="Its tallest peaks, about 6 KM of ice, are named after TENZING NORGAY of Everest.",
         n_at=53.2, narr_y=1560),
    dict(id="hint", s=60.0, e=TW, bg="space", clock="HISTORY", props=find_props, char="uncle", pos=(860, 1050, 300),
         look=(-0.6, 0),
         narr="CLYDE TOMBAUGH found Pluto in 1930. It won't finish ONE lap until about 2178.",
         n_at=60.2, narr_y=1560, say="Who was HE?", say_at=63.6, pitch=150),
    dict(id="twist", s=TW, e=74.5, bg="space", clock="PLOT TWIST", props=twist_props, twist=True,
         narr="Twist: NASA's NEW HORIZONS flew past Pluto carrying some of TOMBAUGH'S ASHES.",
         n_at=TW + 0.2, narr_y=1560),
    dict(id="outro", s=74.5, e=79.5),
]

def intro_extra(frame, d, T):
    if T >= 1.9:
        p = min(ease_back((T - 1.9) / 0.4), 1.2)
        pluto(frame, 540, 1390 + 12 * math.sin(T * 2), 170 * p, T, face=True)

cfg = dict(
    total=79.5, scenes=S,
    intro=dict(lines=[
        (title([("WHAT IF", YEL)], 220), 560, 0.2, "pop"),
        (title([("YOU LIVED ON", WHITE)], 120), 770, 0.75, "right"),
        (title([("PLUTO?", YEL)], 170), 915, 1.05, "left"),
    ], extra=intro_extra),
    outro=dict(lines=[(title([("Would ", WHITE), ("YOU", YEL), (" live", WHITE)], 100), 470, 0.15),
                      (title([("on Pluto?", YEL)], 100), 600, 0.45)],
               row=[("rocket", 1), ("earth", 1), ("kid", 1), ("moon", 1), ("uncle", "hat")]),
    music=[dict(t0=0.2, t1=4.0, drums=False), dict(t0=4.0, t1=18.0, melody=True),
           dict(t0=18.0, t1=32.0, minor=True), dict(t0=32.0, t1=TW - 0.15, melody=True),
           dict(t0=TW + 2.5, t1=79.5, melody=True)],
    drones=[dict(t0=18.0, dur=7.0, g=0.18), dict(t0=60.0, dur=7.0, g=0.15)],
    fx=[("whoosh", 5.0, 0.3), ("tick", 12.0, 0.3), ("tick", 14.0, 0.3), ("wind", 18.3, 0.25, dict(dd=6.0)),
        ("powerdown", 25.6, 0.25), ("pop", 35.6, 0.25), ("pop", 37.0, 0.25), ("ding", 41.0, 0.2),
        ("tick", 47.0, 0.3), ("tick", 49.0, 0.3), ("rumble", 53.3, 0.25, dict(dd=2.0))],
)

if __name__ == "__main__":
    E.main(cfg, "what_if_you_lived_on_pluto")
