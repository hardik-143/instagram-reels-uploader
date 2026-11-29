#!/usr/bin/env python3
"""What if you were a camel for a day? Facts (dromedary): camel is Rajasthan's state animal (Business Standard / PTI,
2014). Hump stores fat, not water, up to 80 lb (~36 kg) (LiveScience 'Do camels really have water in their humps?';
National Geographic 'Arabian camel'). Can lose almost 40% of body-fluid weight before it is fatal; dehydrated humans
usually die past ~15% (HowStuffWorks 'How long can a camel go without water?'). In the hottest months body temperature
swings ~33-40 C, so camels sweat less (HowStuffWorks); 'rarely sweat' (NatGeo). Elliptical (oval) red blood cells keep
blood flowing when dehydrated (HowStuffWorks). Nostrils close against sand, two rows of long eyelashes, big thick
footpads (NatGeo). A very thirsty camel can drink 30 gallons (113 L) in 13 minutes (NatGeo; HowStuffWorks).
Twist: camels originated in North America ~45 million years ago (LiveScience; NatGeo); a ~3.4-3.5-million-year-old
giant camel leg bone from Ellesmere Island, Canadian High Arctic, identified by collagen fingerprinting, ~30% bigger
than modern camels (Rybczynski et al., Nature Communications 2013; Science News, LiveScience, NatGeo 2013); researchers
suggest the hump may have helped in sparse Arctic winters (Science News quoting Christine Janis)."""
import math
import numpy as np
from PIL import Image, ImageDraw
import engine as E
from engine import YEL, WHITE, OUTL, W, H, title, comp, ease_back, ease_out, clamp, text_sprite
from make_reel import grad, paste_c

TW = 60.0
SAND, SAND_D, SAND_L = (214, 168, 108), (176, 128, 78), (236, 204, 150)
SNOUT = (196, 150, 96)

_txt = {}
def label(txt, size=56, col=WHITE):
    k = (txt, size, col)
    if k not in _txt: _txt[k] = text_sprite([(txt, col)], size, stroke=8)
    return _txt[k]

def top_label(frame, txt, y=380, col=YEL, size=68):
    l = label(txt, size, col); comp(frame, l, 540 - l.width / 2, y)

def lab_at(frame, txt, x, y, col=WHITE, size=52):
    l = label(txt, size, col); comp(frame, l, x - l.width / 2, y - l.height / 2)

def camel(B, T, talk=0.0, blink=False, look=(0, 0), state=1):
    """Side-view cartoon dromedary facing right. state: 1 normal, "shut" = nostrils shut + eyes squeezed."""
    S = 2 * B
    L = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    u = S / 200.0
    lw = lambda w: max(1, int(round(w * u)))
    def EL(b, fill, w=2.6):
        d.ellipse([v * u for v in b], fill=fill, outline=OUTL if w else None, width=lw(w) if w else 0)
    def PG(pts, fill, w=2.6):
        d.polygon([(x * u, y * u) for x, y in pts], fill=fill, outline=OUTL if w else None, width=lw(w) if w else 0)
    def LN(pts, w=2.6, fill=OUTL):
        d.line([(x * u, y * u) for x, y in pts], fill=fill, width=lw(w), joint="curve")
    sw = math.sin(T * 3.0) * 2.0
    # tail
    LN([(36, 104), (28, 126), (30, 140)], 3.2, SAND_D)
    # back legs (far side darker)
    for (x, col) in ((62, SAND_D), (126, SAND_D), (52, SAND), (116, SAND)):
        PG([(x - 6, 128), (x + 6, 128), (x + 5 + sw * 0.3, 166), (x + 4, 188), (x - 4, 188), (x - 5 + sw * 0.3, 166)], col)
        EL((x - 9, 184, x + 9, 194), SAND_L, 2.0)   # wide footpad
    # body + hump
    EL((34, 92, 150, 140), SAND)
    EL((62, 52, 124, 112), SAND)
    PG([(66, 96), (120, 96), (122, 108), (64, 108)], SAND, w=0)
    LN([(70, 70), (82, 60), (100, 56)], 1.8, SAND_L)
    # neck
    PG([(130, 104), (148, 120), (172, 70), (158, 58)], SAND)
    EL((122, 96, 152, 128), SAND, w=0)
    # head
    EL((150, 36, 186, 66), SAND)
    EL((172, 44, 198, 70), SNOUT)                   # muzzle
    # ear
    PG([(156, 40), (152, 28), (162, 36)], SAND_D, 2.0)
    # nostril
    if state == "shut":
        LN([(188, 50), (194, 52)], 2.0)
    else:
        EL((187, 48, 193, 54), OUTL, w=0)
    # mouth with talk
    gap = 5 * talk
    LN([(178, 62), (196, 62 + gap * 0.3)], 2.0)
    if gap > 0.5:
        PG([(180, 62), (195, 62), (190, 62 + gap), (182, 62 + gap)], (120, 50, 50), 1.6)
    # eye + double eyelashes
    ex, ey = 166, 46
    if blink or state == "shut":
        d.arc([(ex - 6) * u, (ey - 4) * u, (ex + 6) * u, (ey + 4) * u], 0, 180, fill=OUTL, width=lw(2.4))
    else:
        EL((ex - 6, ey - 6, ex + 6, ey + 6), WHITE, 2.0)
        px, py = ex + 1 + look[0] * 2, ey + look[1] * 2
        EL((px - 3, py - 3, px + 3, py + 3), (25, 18, 14), w=0)
        EL((px - 2, py - 2.4, px - 0.6, py - 1), WHITE, w=0)
    for k in range(4):
        LN([(ex - 5 + k * 3.4, ey - 6), (ex - 7 + k * 3.4, ey - 11)], 1.6)
        LN([(ex - 4 + k * 3.4, ey - 8), (ex - 5 + k * 3.4, ey - 13)], 1.2)
    return L.reduce(2)

_draw_orig = E.draw_char
def draw_char(kind, B, T, talk=0.0, blink=False, look=(0, 0), state=1):
    if kind == "camel":
        return camel(B, T, talk, blink, look, state)
    return _draw_orig(kind, B, T, talk, blink, look, state)
E.draw_char = draw_char

# ---------------------------------------------------------------- backgrounds
_bgc = {}
def desert(kind="day"):
    if kind in _bgc: return _bgc[kind]
    sky = {"day": [(0, (110, 190, 240)), (0.65, (250, 220, 170)), (1, (250, 220, 170))],
           "dawn": [(0, (110, 100, 190)), (0.5, (255, 160, 120)), (1, (255, 210, 150))],
           "storm": [(0, (190, 140, 90)), (0.6, (220, 170, 110)), (1, (220, 170, 110))]}[kind]
    img = grad(sky, W, H); d = ImageDraw.Draw(img)
    if kind != "storm":
        d.ellipse([900, 820, 1000, 920], fill=(255, 236, 160))
    d.polygon([(0, 1150), (300, 1060), (620, 1130), (900, 1050), (1080, 1100), (1080, H), (0, H)], fill=(226, 180, 120))
    d.rectangle([0, 1340, W, H], fill=(238, 200, 140))
    rng = np.random.default_rng(4)
    for _ in range(12):
        x, y = rng.uniform(0, W), rng.uniform(1380, 1880)
        d.arc([x - 90, y - 20, x + 90, y + 20], 200, 340, fill=(214, 170, 110), width=5)
    _bgc[kind] = img
    return img

def arctic():
    if "arc" in _bgc: return _bgc["arc"]
    img = grad([(0, (40, 60, 120)), (0.6, (150, 190, 230)), (1, (200, 225, 245))], W, H); d = ImageDraw.Draw(img)
    for k, col in enumerate(((90, 230, 160), (120, 200, 255))):   # aurora ribbons
        pts = [(x, 520 + k * 70 + 50 * math.sin(x / 140 + k)) for x in range(0, W + 30, 30)]
        d.line(pts, fill=col, width=26)
    d.polygon([(0, 1100), (320, 1000), (700, 1080), (1080, 990), (1080, H), (0, H)], fill=(230, 240, 250))
    d.rectangle([0, 1340, W, H], fill=(245, 250, 255))
    for x in (120, 930):   # snowy conifers
        d.polygon([(x, 900), (x - 90, 1180), (x + 90, 1180)], fill=(60, 110, 90), outline=OUTL)
        d.polygon([(x, 900), (x - 40, 1000), (x + 40, 1000)], fill=WHITE)
        d.rectangle([x - 12, 1180, x + 12, 1240], fill=(96, 70, 52))
    _bgc["arc"] = img
    return img

def bg_day(T): return desert("day")
def bg_dawn(T): return desert("dawn")
def bg_storm(T):
    img = desert("storm").copy(); d = ImageDraw.Draw(img, "RGBA")
    for k in range(80):
        x = (k * 97 + T * 900) % (W + 200) - 100
        y = 500 + (k * 53) % 900
        d.line([(x, y), (x - 40, y + 6)], fill=(150, 100, 60, 170), width=4)
    return img
def bg_arctic(T):
    img = arctic().copy(); d = ImageDraw.Draw(img)
    for k in range(40):
        x = (k * 131 + 30 * math.sin(T + k)) % W
        y = (k * 211 + T * 120) % 1400 + 300
        d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=WHITE)
    return img

CAM = (520, 1100, 700)

# ---------------------------------------------------------------- props
def wake_props(frame, d, T, sc):
    lt = T - sc["s"]
    if lt > 0.6: top_label(frame, "THAR DESERT", 400, YEL, 90)
    if lt > 2.4: lab_at(frame, "RAJASTHAN'S STATE ANIMAL", 540, 620, WHITE, 56)

def hump_props(frame, d, T, sc):
    lt = T - sc["s"]
    top_label(frame, "WHAT'S IN THE HUMP?", 400, WHITE, 72)
    if lt > 1.0:
        k = clamp((lt - 1.0) / 0.35)
        paste_c(frame, label("WATER", 70, (150, 200, 255)), 300, 640, 0.3 + 0.7 * ease_back(k))
    if lt > 2.0:
        d.line([(200, 640), (400, 640)], fill=(230, 40, 40), width=12)
    if lt > 2.6:
        k = clamp((lt - 2.6) / 0.35)
        paste_c(frame, label("FAT! ~36 KG", 76, YEL), 740, 640, 0.3 + 0.7 * ease_back(k))
        d.line([(700, 700), (560, 830)], fill=WHITE, width=8)
        d.ellipse([546, 806, 574, 834], fill=WHITE, outline=OUTL, width=4)

def bars_props(frame, d, T, sc):
    lt = T - sc["s"]
    g1 = ease_out(clamp((lt - 0.5) / 1.6)); g2 = ease_out(clamp((lt - 2.4) / 1.8))
    x0, full = 120, 840
    d.rounded_rectangle([x0, 960, x0 + full * 0.15 / 0.4 * g1 + 10, 1030], radius=20, fill=(255, 110, 90), outline=OUTL, width=6)
    d.rounded_rectangle([x0, 1150, x0 + full * g2 + 10, 1220], radius=20, fill=SAND, outline=OUTL, width=6)
    if lt > 0.6: comp(frame, label("HUMAN DANGER: ~15%", 54, WHITE), x0, 880)
    if lt > 2.5: comp(frame, label("CAMEL: ALMOST 40%", 54, YEL), x0, 1070)
    if lt > 0.3: top_label(frame, "BODY FLUID LOST", 400, YEL, 88)

def therm(d, x, frac, col):
    d.rounded_rectangle([x - 40, 780, x + 40, 1140], radius=40, fill=WHITE, outline=OUTL, width=8)
    d.ellipse([x - 75, 1100, x + 75, 1250], fill=col, outline=OUTL, width=8)
    lvl = 1130 - 330 * frac
    d.rectangle([x - 20, lvl, x + 20, 1130], fill=col)

def heat_props(frame, d, T, sc):
    lt = T - sc["s"]
    ph = clamp((lt - 0.5) / 5.0)
    temp = 33 + 7 * (0.5 - 0.5 * math.cos(ph * math.pi * 2))
    therm(d, 940, (temp - 30) / 12, (240, 80, 50))
    if lt > 0.3: top_label(frame, f"BODY TEMP: {temp:.0f} °C", 400, YEL, 84)

def blood_props(frame, d, T, sc):
    lt = T - sc["s"]
    top_label(frame, "RED BLOOD CELLS", 400, YEL, 88)
    g1 = min(ease_back(clamp((lt - 0.6) / 0.4)), 1.1); g2 = min(ease_back(clamp((lt - 2.2) / 0.4)), 1.1)
    for k in range(3):
        cx, cy = 260, 820 + k * 150
        r = 60 * g1
        if r > 2:
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(220, 50, 60), outline=OUTL, width=6)
            d.ellipse([cx - r * 0.45, cy - r * 0.45, cx + r * 0.45, cy + r * 0.45], fill=(180, 30, 45))
    for k in range(3):
        cx = 820 + 30 * math.sin(T * 3 + k); cy = 820 + k * 150
        rx, ry = 90 * g2, 48 * g2
        if rx > 2:
            d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(220, 50, 60), outline=OUTL, width=6)
    if lt > 1.0: lab_at(frame, "HUMAN", 260, 1270, WHITE, 52)
    if lt > 2.6: lab_at(frame, "CAMEL: OVAL", 820, 1270, YEL, 52)

def storm_props(frame, d, T, sc):
    lt = T - sc["s"]
    if lt > 0.3: top_label(frame, "SANDSTORM!", 400, YEL, 100)
    if lt > 2.2: lab_at(frame, "2 ROWS OF EYELASHES", 540, 620, WHITE, 56)

def bucket(d, x, y, fill):
    d.polygon([(x - 46, y - 60), (x + 46, y - 60), (x + 34, y + 40), (x - 34, y + 40)], fill=(150, 160, 175), outline=OUTL)
    d.line([(x - 46, y - 60), (x + 46, y - 60), (x + 34, y + 40), (x - 34, y + 40), (x - 46, y - 60)], fill=OUTL, width=5)
    if fill > 0:
        top = y + 40 - 96 * fill
        d.rectangle([x - 34, min(top, y + 34), x + 34, y + 34], fill=(90, 170, 240))

def drink_props(frame, d, T, sc):
    lt = T - sc["s"]
    p = clamp((lt - 0.5) / 5.5)
    litres = int(113 * p); mins = 13 * p
    n = 6   # ~19 L buckets
    for k in range(n):
        f = clamp(1 - (p * n - k))
        bucket(d, 130 + k * 165, 1260, f)
    if lt > 0.3: top_label(frame, f"{litres} L IN {mins:.0f} MIN", 400, YEL, 96)

def hint_props(frame, d, T, sc):
    lt = T - sc["s"]
    if lt > 0.4: top_label(frame, "BORN FOR THE DESERT?", 400, YEL, 80)

def twist_props(frame, d, T, sc):
    lt = T - sc["s"]
    if lt > 0.3: top_label(frame, "CANADIAN ARCTIC", 400, YEL, 92)
    if lt > 1.6: lab_at(frame, "3.5 MILLION YEARS AGO", 540, 620, WHITE, 58)
    if lt > 3.0: lab_at(frame, "~30% BIGGER", 540, 710, YEL, 58)

S = [
    dict(id="intro", s=0.0, e=4.0),
    dict(id="wake", s=4.0, e=11.0, bg_fn=bg_dawn, clock="6:00 AM", props=wake_props, char="camel", pos=CAM,
         narr="You wake up as a CAMEL in the THAR desert. RAJASTHAN's state animal!", n_at=4.2,
         say="Ooh, TALL view!", say_at=8.0, pitch=230),
    dict(id="hump", s=11.0, e=18.0, bg_fn=bg_day, clock="YOUR HUMP", props=hump_props, char="camel", pos=CAM,
         narr="Your hump is NOT a water tank. It stores FAT, up to about 36 KG.", n_at=11.2),
    dict(id="fluid", s=18.0, e=25.0, bg_fn=bg_day, clock="NO WATER", props=bars_props, char="camel",
         pos=(860, 1330, 260), look=(-0.5, -0.3),
         narr="You can lose ALMOST 40% of your body fluid. Humans are in danger past ~15%.", n_at=18.2, narr_y=1560),
    dict(id="heat", s=25.0, e=32.0, bg_fn=bg_day, clock="HEATWAVE", props=heat_props, char="camel",
         pos=(470, 1100, 640),
         narr="Your body warms from about 33 °C to 40 °C by day, so you RARELY sweat.", n_at=25.2,
         say="Sweat? NEVER heard of it.", say_at=28.4, pitch=230),
    dict(id="blood", s=32.0, e=39.0, bg_fn=bg_day, clock="INSIDE YOU", props=blood_props,
         narr="Your red blood cells are OVAL, so blood keeps flowing even when you're dried out.", n_at=32.2,
         narr_y=1560),
    dict(id="storm", s=39.0, e=46.0, bg_fn=bg_storm, clock="3:00 PM", props=storm_props, char="camel",
         state="shut", pos=CAM,
         narr="Sandstorm? Your NOSTRILS CLOSE and TWO ROWS of eyelashes guard your eyes.", n_at=39.2),
    dict(id="drink", s=46.0, e=53.0, bg_fn=bg_day, clock="WATER!", props=drink_props, char="camel",
         pos=(540, 1000, 560),
         narr="Found water! A very thirsty camel can gulp about 113 LITRES in 13 MINUTES.", n_at=46.2,
         narr_y=1560, say="GLUG GLUG GLUG", say_at=49.6, pitch=230),
    dict(id="hint", s=53.0, e=TW, bg_fn=bg_day, clock="QUIZ TIME", props=hint_props, char="kid",
         pos=(540, 1050, 460),
         narr="So camels must have STARTED in hot deserts... right?", n_at=53.2,
         say="Obviously, DESERT!", say_at=56.2, pitch=440),
    dict(id="twist", s=TW, e=67.5, bg_fn=bg_arctic, clock="PLOT TWIST", props=twist_props, char="camel",
         pos=(540, 1080, 620), twist=True,
         narr="Twist: camels began in NORTH AMERICA, and giant camel bones turned up in the ARCTIC.",
         n_at=TW + 0.2, narr_y=1560),
    dict(id="outro", s=67.5, e=72.5),
]

def intro_extra(frame, d, T):
    if T >= 1.9:
        p = min(ease_back((T - 1.9) / 0.4), 1.2)
        spr = camel(max(2, int(300 * p)), T, 0.0, False, (0, 0), 1)
        comp(frame, spr, 540 - spr.width / 2, 1400 - spr.height / 2 + 10 * math.sin(T * 2))

cfg = dict(
    total=72.5, scenes=S,
    intro=dict(lines=[
        (title([("WHAT IF", YEL)], 220), 560, 0.2, "pop"),
        (title([("YOU WERE A", WHITE)], 120), 770, 0.75, "right"),
        (title([("CAMEL?", YEL)], 170), 915, 1.05, "left"),
    ], extra=intro_extra),
    outro=dict(lines=[(title([("Would ", WHITE), ("YOU", YEL), (" swap", WHITE)], 100), 470, 0.15),
                      (title([("for a day?", YEL)], 100), 600, 0.45)],
               row=[("cow", 1), ("kid", 1), ("camel", 1), ("uncle", "hat"), ("chai", 1)]),
    music=[dict(t0=0.2, t1=4.0, drums=False), dict(t0=4.0, t1=18.0, melody=True),
           dict(t0=18.0, t1=32.0, minor=True), dict(t0=32.0, t1=TW - 0.15, melody=True),
           dict(t0=TW + 2.5, t1=72.5, melody=True)],
    drones=[dict(t0=18.0, dur=7.0, g=0.15)],
    fx=[("wind", 4.3, 0.2, dict(dd=4.0)), ("pop", 13.4, 0.25), ("crash", 13.0, 0.15), ("ding", 13.8, 0.2),
        ("tick", 26.0, 0.3), ("tick", 28.0, 0.3), ("gale", 39.2, 0.3, dict(dd=6.0)),
        ("splash", 46.6, 0.3), ("bubbles", 47.5, 0.25, dict(dd=3.0)), ("wind", 60.5, 0.2, dict(dd=6.0))],
)

if __name__ == "__main__":
    E.main(cfg, "what_if_you_were_a_camel")
