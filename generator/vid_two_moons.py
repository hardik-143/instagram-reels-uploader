#!/usr/bin/env python3
"""What if Earth had two moons? Facts (checked 2026-11-30):
- 2026 QQ8: mini-moon discovered 20 Aug 2026 by Krisztian Sarneczky, Piszkesteto Observatory, Hungary; first suspected
  to be space junk; MPEC 2026-U95 (29 Oct 2026). About 1-2 m (Sky at Night: 'roughly the size of an adult human';
  Space.com ~2 m, EarthSky ~1 m). Not visible in amateur telescopes (Sky at Night). Expected to escape ~early 2027
  (Space.com, Live Science: ~Jan 2027).
- Earlier mini-moons: 2006 RH120 (2-3 m, 2006-07), 2020 CD3 (~2-3.5 m, Catalina), 2024 PT5 (~10 m, 29 Sep-25 Nov 2024).
- Kamo'oalewa: quasi-moon, ~40-100 m, spectrum like lunar rock (Sharkey et al. 2021); China's Tianwen-2 launched
  28 May 2025, arrived June-July 2026.
- Moon: ~3,474 km wide, ~384,400 km away (NASA).
- A second big moon probably couldn't stay stable for long as tides push moons outward (Briseno et al. 2026 preprint;
  Jutzi & Asphaug 2011) -- hedged.
- Twist: Jutzi & Asphaug (Nature 2011): a ~1,200 km companion moon may have hit the Moon's far side at only
  ~2-3 km/s, piling up as the far-side highlands. Hypothesis -> 'may have'."""
import math
import numpy as np
from PIL import Image
import engine as E
from engine import YEL, WHITE, OUTL, title, draw_char, comp, paste_c, ease_back, ease_out, clamp, text_sprite

TW = 56.0

_txt = {}
def label(txt, size=56, col=WHITE, stroke=8):
    k = (txt, size, col, stroke)
    if k not in _txt: _txt[k] = text_sprite([(txt, col)], size, stroke=stroke)
    return _txt[k]

def center_label(frame, txt, x, y, col=YEL, size=64, stroke=8):
    l = label(txt, size, col, stroke)
    comp(frame, l, x - l.width / 2, y - l.height / 2)

def moon_disc(d, x, y, r, col=(222, 222, 230)):
    d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=OUTL, width=max(3, int(r / 25)))
    for fx, fy, fr in ((-0.4, -0.35, 0.2), (0.3, 0.3, 0.24), (0.35, -0.4, 0.12), (-0.35, 0.35, 0.13)):
        d.ellipse([x + fx * r - fr * r, y + fy * r - fr * r, x + fx * r + fr * r, y + fy * r + fr * r],
                  fill=(192, 192, 206))

def rock(d, x, y, r, col=(140, 120, 105)):
    pts = []
    for i in range(9):
        a = i / 9 * 2 * math.pi
        rr = r * (0.8 + 0.25 * math.sin(i * 2.3))
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    d.polygon(pts, fill=col, outline=OUTL)
    d.line(pts + [pts[0]], fill=OUTL, width=max(3, int(r / 12)))

def earth(frame, T, x, y, s):
    e = draw_char("earth", s, T, 0, False, (0.3, 0), 0)
    paste_c(frame, e, x, y, 1)

# ---------------------------------------------------------------- scene props
def news(frame, d, T, sc):
    lt = T - sc["s"]
    cx, cy = 400, 1030
    d.ellipse([cx - 380, cy - 260, cx + 380, cy + 260], outline=(120, 130, 190), width=4)
    earth(frame, T, cx, cy, 240)
    moon_disc(d, 860, 700, 70)
    center_label(frame, "OUR MOON", 860, 820, WHITE, 40)
    if lt > 1.8:
        a = lt * 1.4
        x, y = cx + 380 * math.cos(a), cy + 260 * math.sin(a)
        rock(d, x, y, 14)
        center_label(frame, "2026 QQ8", x, y + 46, YEL, 44)

def size_props(frame, d, T, sc):
    lt = T - sc["s"]
    p = ease_back(clamp((lt - 0.8) / 0.5))
    if p > 0: rock(d, 760, 1080, 140 * p)
    d.line([(940, 940), (940, 1220)], fill=YEL, width=8)
    for y in (940, 1220): d.line([(915, y), (965, y)], fill=YEL, width=8)
    center_label(frame, "1-2 M", 760, 1270, YEL, 60)

def junk(frame, d, T, sc):
    lt = T - sc["s"]
    # a telescope view: a circle with a fuzzy dot
    d.ellipse([240, 560, 840, 1160], fill=(10, 12, 30), outline=OUTL, width=10)
    for i in range(14):
        a = i * 1.7
        x, y = 540 + 230 * math.cos(a) * ((i % 5) / 5), 860 + 230 * math.sin(a) * ((i % 4) / 4)
        d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(220, 220, 255))
    d.ellipse([530, 850, 550, 870], fill=WHITE)
    if lt < 3.6: center_label(frame, "SPACE JUNK?", 540, 1240, WHITE, 60)
    else: center_label(frame, "NO! A ROCK!", 540, 1240, YEL, 64)
    center_label(frame, "HUNGARY", 540, 470, WHITE, 52)

def faint(frame, d, T, sc):
    lt = T - sc["s"]
    moon_disc(d, 820, 430, 110)
    tw = 0.5 + 0.5 * math.sin(lt * 5)
    c = int(60 + 40 * tw)
    d.ellipse([260 - 4, 420 - 4, 260 + 4, 420 + 4], fill=(c, c, c + 20))
    center_label(frame, "TOO FAINT", 260, 490, YEL, 52)

def leaving(frame, d, T, sc):
    lt = T - sc["s"]
    cx, cy = 540, 1000
    earth(frame, T, cx, cy, 220)
    d.ellipse([cx - 320, cy - 220, cx + 320, cy + 220], outline=(120, 130, 190), width=4)
    if lt < 2.6:
        a = lt * 2.4
        x, y = cx + 320 * math.cos(a), cy + 220 * math.sin(a)
    else:
        a0 = 2.6 * 2.4
        q = (lt - 2.6)
        x = cx + 320 * math.cos(a0) + 240 * q * 1.2
        y = cy + 220 * math.sin(a0) - 160 * q
    rock(d, x, y, 18)
    if lt > 3.2: center_label(frame, "BYE BYE!", 540, 1300, YEL, 64)

def others(frame, d, T, sc):
    lt = T - sc["s"]
    rows = [("2006 RH120", "2-3 M"), ("2020 CD3", "2-3.5 M"), ("2024 PT5", "~10 M"), ("2026 QQ8", "1-2 M")]
    for i, (nm, sz) in enumerate(rows):
        t0 = 0.6 + i * 0.9
        if lt < t0: continue
        p = ease_back(clamp((lt - t0) / 0.4))
        y = 560 + i * 170
        rock(d, 210, y, 34 * p)
        center_label(frame, nm, 500, y, YEL if i == 3 else WHITE, 54)
        center_label(frame, sz, 820, y, WHITE, 48)

def quasi(frame, d, T, sc):
    lt = T - sc["s"]
    moon_disc(d, 250, 640, 130)
    p = ease_out(clamp((lt - 0.6) / 1.6))
    rock(d, 250 + 520 * p, 640 + 380 * p, 40, (170, 165, 160))
    center_label(frame, "KAMOOALEWA", 760, 1110, YEL, 54)
    center_label(frame, "40-100 M", 760, 1180, WHITE, 46)
    if lt > 2.6:
        sx = 560 + 120 * math.sin(lt * 1.5)
        d.rectangle([sx - 30, 880, sx + 30, 920], fill=(230, 200, 90), outline=OUTL, width=3)
        d.rectangle([sx - 100, 890, sx - 34, 910], fill=(60, 90, 170), outline=OUTL, width=3)
        d.rectangle([sx + 34, 890, sx + 100, 910], fill=(60, 90, 170), outline=OUTL, width=3)
        center_label(frame, "TIANWEN-2", sx, 830, WHITE, 40)

def big(frame, d, T, sc):
    lt = T - sc["s"]
    cx, cy = 540, 960
    d.ellipse([cx - 420, cy - 250, cx + 420, cy + 250], outline=(120, 130, 190), width=4)
    d.ellipse([cx - 270, cy - 160, cx + 270, cy + 160], outline=(120, 130, 190), width=4)
    earth(frame, T, cx, cy, 200)
    a = lt * 0.9
    moon_disc(d, cx + 420 * math.cos(a), cy + 250 * math.sin(a), 80)
    b = lt * 1.4 + 2.5
    moon_disc(d, cx + 270 * math.cos(b), cy + 160 * math.sin(b), 62, (230, 215, 200))
    if lt > 3.0: center_label(frame, "UNSTABLE!", 540, 620, YEL, 64)

def twist_props(frame, d, T, sc):
    lt = T - sc["s"]
    p = ease_out(clamp((lt - 1.0) / 3.0))
    mx, my = 640, 1000
    sx = 140 + (mx - 230 - 140) * p
    if p < 0.98:
        moon_disc(d, sx, my, 70, (230, 215, 200))
        moon_disc(d, mx, my, 230)
    else:
        moon_disc(d, mx, my, 230)
        # splat: thick far-side crust bulge on the left
        d.pieslice([mx - 250, my - 200, mx - 150, my + 200], 90, 270, fill=(200, 190, 175), outline=OUTL, width=5)
    if lt > 4.2:
        center_label(frame, "1,200 KM MOON", 540, 620, WHITE, 50)
        center_label(frame, "SPLAT!", 540, 700, YEL, 72)

S = [
    dict(id="intro", s=0.0, e=4.0),
    dict(id="news", s=4.0, e=10.5, bg="space", clock="RIGHT NOW", props=news,
         narr="Right now, Earth HAS a second moon: a tiny rock called 2026 QQ8.", n_at=4.2),
    dict(id="size", s=10.5, e=17.0, bg="space", clock="1-2 METRES", char="kid", pos=(330, 1080, 380),
         props=size_props, look=(0.5, 0),
         narr="It's only about 1-2 METRES wide. Roughly the size of a PERSON.", n_at=10.7,
         say="Same size as ME?", say_at=13.6, pitch=520),
    dict(id="junk", s=17.0, e=23.5, bg="night", clock="AUGUST 2026", props=junk,
         narr="Spotted in AUGUST from HUNGARY. At first, astronomers thought it was SPACE JUNK.", n_at=17.2),
    dict(id="faint", s=23.5, e=30.0, bg="night", clock="CAN YOU SEE IT?", char="uncle", pos=(500, 1100, 380),
         props=faint, look=(-0.5, -0.6),
         narr="Can you see it? NO. It's too faint even for backyard TELESCOPES.", n_at=23.7,
         say="Where is it?", say_at=26.6, pitch=300),
    dict(id="leave", s=30.0, e=36.5, bg="space", clock="EARLY 2027", props=leaving,
         narr="It's just a guest. It should escape Earth's grip around NEW YEAR.", n_at=30.2),
    dict(id="others", s=36.5, e=43.0, bg="space", clock="MINI-MOONS", props=others,
         narr="Earth catches mini-moons now and then. It happened in 2006, 2020 and 2024 too.", n_at=36.7),
    dict(id="quasi", s=43.0, e=49.5, bg="space", clock="QUASI-MOON", props=quasi,
         narr="China's TIANWEN-2 is visiting a 'QUASI-MOON' that may be a CHUNK of our Moon.", n_at=43.2),
    dict(id="big", s=49.5, e=TW, bg="space", clock="TWO BIG MOONS?", props=big,
         narr="But a second BIG moon? As tides push moons outward, it probably wouldn't stay STABLE.",
         n_at=49.7),
    dict(id="twist", s=TW, e=64.5, bg="space", clock="WAIT...", props=twist_props, twist=True,
         narr="Twist: Earth may have HAD two moons! A small one may have SPLATTED into ours.", n_at=56.9),
    dict(id="outro", s=64.5, e=69.5),
]

def intro_extra(frame, d, T):
    if T >= 1.9:
        p = ease_back((T - 1.9) / 0.4)
        spr = draw_char("moon", 260, T, 0, False, (0.3, 0), 1)
        paste_c(frame, spr, 420, 1420, p)
        if p > 0.3: rock(d, 720, 1400, 36 * min(1, p))

cfg = dict(
    total=69.5, scenes=S,
    intro=dict(lines=[
        (title([("WHAT IF", YEL)], 220), 560, 0.2, "pop"),
        (title([("EARTH HAD", WHITE)], 140), 790, 0.75, "right"),
        (title([("TWO MOONS?", YEL)], 140), 960, 1.3, "pop"),
    ], extra=intro_extra),
    outro=dict(lines=[(title([("Would ", WHITE), ("YOU", YEL), (" want", WHITE)], 90), 450, 0.15),
                      (title([("two moons?", WHITE)], 90), 570, 0.45)],
               row=[("moon", 1), ("earth", 0), ("kid", 1), ("uncle", 1), ("rocket", 1)]),
    music=[dict(t0=0.2, t1=4.0, drums=False), dict(t0=4.0, t1=TW - 0.15, melody=True),
           dict(t0=64.5, t1=69.5, melody=True)],
    fx=[("pop", 11.4, 0.3), ("ding", 20.8, 0.3), ("whoosh", 33.0, 0.35), ("pop", 37.2, 0.25),
        ("pop", 38.1, 0.25), ("pop", 39.0, 0.25), ("pop", 39.9, 0.25), ("rumble", 50.0, 0.25, dict(dd=4.0)),
        ("crash", 60.0, 0.4)],
)

if __name__ == "__main__":
    E.main(cfg, "what_if_two_moons")
