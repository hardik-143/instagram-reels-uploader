#!/usr/bin/env python3
"""What if you met a time traveller? Facts: Stephen Hawking held a party for time travellers on 28 June 2009 at
Gonville and Caius College, Cambridge, with balloons, champagne and nibbles; he sent the invitations only after the
party; nobody came; he waited a few hours and called it experimental evidence that time travel is not possible
(Wikipedia 'Hawking's time traveller party'; Euronews Culture Re-View 28 Jun 2023). In a January 1991 Cambridge
Darwin lecture he said the best evidence against time travel is that 'we have not been invaded by hordes of tourists
from the future' (Quote Investigator; Phys. Rev. D 1992 'Chronology protection conjecture'). Travel into the future is
real: cosmonaut Sergei Krikalev's 803 days in orbit left him about 0.02 s 'younger' (Wikipedia; Guinness 'Greatest
time dilation'). In wormhole time-machine designs the machine only reaches back to when it was set up; 'travel between
arbitrary times is not provided' (Univ. of Rochester AST102 lecture 21). Twist: Hawking's 2018 Westminster Abbey
thanksgiving service invited applicants born as late as 2038 (NPR, 12 May 2018)."""
import math
from PIL import Image, ImageDraw
import engine as E
from engine import YEL, WHITE, OUTL, W, H, title, comp, ease_back, ease_out, clamp, text_sprite
from make_reel import grad

TW = 60.0
RED = (240, 70, 80)
GOLD = (250, 200, 70)

_txt = {}
def label(txt, size=56, col=WHITE):
    k = (txt, size, col)
    if k not in _txt: _txt[k] = text_sprite([(txt, col)], size, stroke=8)
    return _txt[k]

def top_label(frame, txt, y=380, col=YEL, size=68):
    l = label(txt, size, col); comp(frame, l, 540 - l.width / 2, y)

def lab_at(frame, txt, x, y, col=WHITE, size=52):
    l = label(txt, size, col); comp(frame, l, x - l.width / 2, y - l.height / 2)

# ---------------------------------------------------------------- backgrounds
_bgc = {}
def hall():
    if "h" in _bgc: return _bgc["h"]
    img = grad([(0, (120, 60, 110)), (1, (60, 30, 70))], W, H); d = ImageDraw.Draw(img)
    for x in range(0, W, 120):
        d.rectangle([x, 400, x + 60, 1240], fill=(130, 68, 120))
    d.rectangle([0, 1240, W, H], fill=(110, 70, 50))
    for x in range(0, W, 90):
        d.line([(x, 1240), (x - 60, H)], fill=(90, 56, 40), width=4)
    _bgc["h"] = img
    return img

def plain(kind):
    if kind in _bgc: return _bgc[kind]
    cols = {"lab": [(0, (34, 40, 96)), (1, (14, 16, 48))],
            "space": [(0, (10, 12, 40)), (1, (30, 20, 70))],
            "warm": [(0, (255, 210, 150)), (1, (245, 170, 110))]}[kind]
    img = grad(cols, W, H)
    if kind == "space":
        d = ImageDraw.Draw(img)
        for k in range(90):
            x = (k * 397) % W; y = (k * 619) % H; r = 2 + k % 3
            d.ellipse([x - r, y - r, x + r, y + r], fill=(230, 230, 255))
    _bgc[kind] = img
    return img

def bg_hall(T): return hall()
def bg_lab(T): return plain("lab")
def bg_space(T): return plain("space")
def bg_warm(T): return plain("warm")

# ---------------------------------------------------------------- party pieces
def balloon(d, x, y, col, T, k):
    y = y + 12 * math.sin(T * 2 + k)
    d.line([(x, y + 70), (x + 10 * math.sin(T + k), y + 230)], fill=WHITE, width=4)
    d.ellipse([x - 55, y - 70, x + 55, y + 70], fill=col, outline=OUTL, width=6)
    d.ellipse([x - 30, y - 45, x - 12, y - 15], fill=(255, 255, 255))

def table(d, glasses=True):
    d.rounded_rectangle([150, 1110, 930, 1150], radius=12, fill=(250, 250, 250), outline=OUTL, width=7)
    d.rectangle([200, 1150, 230, 1260], fill=(140, 90, 60), outline=OUTL, width=5)
    d.rectangle([850, 1150, 880, 1260], fill=(140, 90, 60), outline=OUTL, width=5)
    if glasses:
        for x in (270, 380, 700, 810):
            d.polygon([(x - 26, 1000), (x + 26, 1000), (x + 8, 1060), (x - 8, 1060)], fill=GOLD, outline=OUTL)
            d.line([(x, 1060), (x, 1100)], fill=OUTL, width=6)
            d.line([(x - 22, 1104), (x + 22, 1104)], fill=OUTL, width=6)
        # bottle
        d.rounded_rectangle([515, 940, 565, 1106], radius=14, fill=(40, 110, 60), outline=OUTL, width=6)
        d.rectangle([528, 900, 552, 944], fill=(40, 110, 60), outline=OUTL, width=5)
        d.rectangle([515, 1000, 565, 1040], fill=GOLD, outline=OUTL, width=4)

def banner(frame, d, y=500):
    d.rounded_rectangle([90, y, 990, y + 120], radius=20, fill=(255, 245, 220), outline=OUTL, width=8)
    lab_at(frame, "WELCOME, TIME TRAVELLERS", 540, y + 60, RED, 54)

def party_props(frame, d, T, sc):
    lt = T - sc["s"]
    for k, (x, col) in enumerate(((150, RED), (930, (90, 170, 255)), (820, YEL))):
        if lt > 0.3 + k * 0.4: balloon(d, x, 700 + (k == 2) * 60, col, T, k)
    banner(frame, d)
    table(d)
    if lt > 0.3: top_label(frame, "28 JUNE 2009", 340, YEL, 80)

def envelope(d, cx, cy, s=1.0):
    w, h = 260 * s, 170 * s
    d.rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], fill=(255, 250, 235), outline=OUTL, width=7)
    d.line([(cx - w / 2, cy - h / 2), (cx, cy + 10 * s), (cx + w / 2, cy - h / 2)], fill=OUTL, width=6)
    d.ellipse([cx - 22 * s, cy - 4 * s, cx + 22 * s, cy + 40 * s], fill=RED, outline=OUTL, width=4)

def invite_props(frame, d, T, sc):
    lt = T - sc["s"]
    if lt > 0.3: top_label(frame, "THE INVITATIONS", 380, YEL, 80)
    p = ease_out(clamp((lt - 1.0) / 1.5))
    envelope(d, 540, 760 - 40 * p, 1.4)
    if lt > 2.0: lab_at(frame, "SENT: 29 JUNE", 540, 960, RED, 76)
    if lt > 3.2: lab_at(frame, "(THE DAY AFTER)", 540, 1060, WHITE, 60)
    if lt > 4.4: lab_at(frame, "NO RSVP NEEDED", 540, 1180, YEL, 56)

def clockface(d, cx, cy, r, T, speed):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255), outline=OUTL, width=8)
    for k in range(12):
        a = k * math.pi / 6
        d.line([(cx + 0.82 * r * math.sin(a), cy - 0.82 * r * math.cos(a)),
                (cx + 0.94 * r * math.sin(a), cy - 0.94 * r * math.cos(a))], fill=OUTL, width=5)
    a1 = T * speed; a2 = T * speed / 12
    d.line([(cx, cy), (cx + 0.8 * r * math.sin(a1), cy - 0.8 * r * math.cos(a1))], fill=OUTL, width=7)
    d.line([(cx, cy), (cx + 0.5 * r * math.sin(a2), cy - 0.5 * r * math.cos(a2))], fill=RED, width=9)

def empty_props(frame, d, T, sc):
    lt = T - sc["s"]
    banner(frame, d)
    table(d)
    clockface(d, 840, 760, 90, T, 4.0)
    if lt > 0.3: top_label(frame, "NOBODY CAME", 340, YEL, 84)
    if lt > 2.2 and (lt * 2) % 1 < 0.6: lab_at(frame, "...", 300, 760, WHITE, 90)

def tourist_props(frame, d, T, sc):
    lt = T - sc["s"]
    if lt > 0.3: top_label(frame, "WHERE ARE THEY?", 380, YEL, 84)
    for k in range(5):
        x = 160 + k * 190; y = 1210
        a = clamp((lt - 1.0 - k * 0.3) / 0.4)
        if a > 0:
            d.ellipse([x - 40, y - 240, x + 40, y - 160], outline=(200, 200, 230), width=6)
            d.rounded_rectangle([x - 50, y - 160, x + 50, y], radius=30, outline=(200, 200, 230), width=6)
            lab_at(frame, "?", x, y - 90, YEL, 60)
    if lt > 3.0: lab_at(frame, "TOURISTS FROM THE FUTURE: 0", 540, 640, WHITE, 52)

def future_props(frame, d, T, sc):
    lt = T - sc["s"]
    if lt > 0.3: top_label(frame, "FUTURE: OPEN", 380, YEL, 84)
    clockface(d, 270, 1040, 110, T, 3.0)
    clockface(d, 810, 1040, 110, T, 1.2)
    lab_at(frame, "HOME", 270, 1200, WHITE, 52)
    lab_at(frame, "FAST TRAVELLER", 810, 1200, YEL, 52)
    if lt > 2.0: lab_at(frame, "TICKS SLOWER", 810, 880, WHITE, 48)

def orbit_props(frame, d, T, sc):
    lt = T - sc["s"]
    d.ellipse([340, 760, 740, 1160], fill=(70, 140, 230), outline=OUTL, width=8)
    d.ellipse([420, 820, 560, 940], fill=(90, 190, 110))
    d.ellipse([560, 980, 690, 1100], fill=(90, 190, 110))
    d.ellipse([240, 660, 840, 1260], outline=(200, 200, 255), width=4)
    a = T * 1.6
    sx, sy = 540 + 300 * math.cos(a), 960 + 300 * math.sin(a)
    d.rectangle([sx - 50, sy - 12, sx + 50, sy + 12], fill=(140, 180, 255), outline=OUTL, width=4)
    d.rectangle([sx - 16, sy - 20, sx + 16, sy + 20], fill=(220, 220, 230), outline=OUTL, width=4)
    if lt > 0.3: top_label(frame, "803 DAYS IN ORBIT", 380, YEL, 80)
    if lt > 3.0: lab_at(frame, "= 0.02 SECONDS INTO THE FUTURE", 540, 560, WHITE, 46)

def worm_props(frame, d, T, sc):
    lt = T - sc["s"]
    if lt > 0.3: top_label(frame, "GOING BACK?", 380, YEL, 84)
    for k in range(8):
        r = 60 + k * 26 + 6 * math.sin(T * 3 - k)
        col = (120 + k * 15, 80 + k * 10, 230)
        d.ellipse([540 - r * 1.6, 780 - r, 540 + r * 1.6, 780 + r], outline=col, width=8)
    if lt > 2.0: lab_at(frame, "MACHINE SWITCHED ON", 540, 1080, WHITE, 54)
    if lt > 3.2: lab_at(frame, "= EARLIEST STOP", 540, 1160, YEL, 54)

def yet_props(frame, d, T, sc):
    lt = T - sc["s"]
    if lt > 0.3: top_label(frame, "MAYBE...", 380, YEL, 90)
    d.rounded_rectangle([600, 760, 960, 1240], radius=30, fill=(90, 100, 130), outline=OUTL, width=8)
    d.ellipse([680, 820, 880, 1020], fill=(40, 46, 70), outline=OUTL, width=6)
    d.rounded_rectangle([660, 1080, 900, 1160], radius=12, fill=(60, 60, 80), outline=OUTL, width=5)
    if lt > 1.4: lab_at(frame, "UNDER", 780, 900, YEL, 52)
    if lt > 1.4: lab_at(frame, "CONSTRUCTION", 780, 960, YEL, 40)
    if lt > 2.8: lab_at(frame, "NOT BUILT YET", 780, 1120, WHITE, 40)

def twist_props(frame, d, T, sc):
    lt = T - sc["s"]
    if lt > 0.3: top_label(frame, "2018, LONDON", 380, YEL, 84)
    envelope(d, 540, 760, 1.5)
    if lt > 1.6: lab_at(frame, "WESTMINSTER ABBEY", 540, 960, WHITE, 60)
    if lt > 3.0: lab_at(frame, "BORN UP TO 2038?", 540, 1070, YEL, 70)
    if lt > 4.2: lab_at(frame, "YOU'RE INVITED", 540, 1170, WHITE, 54)

KID_L = (250, 960, 360)

S = [
    dict(id="intro", s=0.0, e=4.0),
    dict(id="party", s=4.0, e=11.0, bg_fn=bg_hall, clock="CAMBRIDGE", props=party_props,
         narr="On 28 JUNE 2009, Stephen Hawking threw a PARTY. Balloons, CHAMPAGNE, snacks.", n_at=4.2),
    dict(id="invite", s=11.0, e=18.0, bg_fn=bg_warm, clock="THE CATCH", props=invite_props,
         narr="The catch? He sent the INVITATIONS the DAY AFTER. Only a TIME TRAVELLER could come.", n_at=11.2),
    dict(id="empty", s=18.0, e=25.0, bg_fn=bg_hall, clock="WAITING", props=empty_props, char="kid", pos=KID_L,
         look=(1, 0), narr="He waited for HOURS. Nobody came. He called it EXPERIMENTAL evidence against time travel.",
         n_at=18.2, say="Anyone?", say_at=21.5, pitch=440),
    dict(id="tourist", s=25.0, e=32.0, bg_fn=bg_lab, clock="1991", props=tourist_props,
         narr="His best evidence, he joked: we haven't been flooded by TOURISTS from the FUTURE.", n_at=25.2),
    dict(id="future", s=32.0, e=39.0, bg_fn=bg_lab, clock="REAL PHYSICS", props=future_props,
         narr="But travel to the FUTURE is real. Move FAST and your clock ticks SLOWER.", n_at=32.2),
    dict(id="orbit", s=39.0, e=46.0, bg_fn=bg_space, clock="RECORD", props=orbit_props,
         narr="One cosmonaut spent 803 DAYS in orbit. He came back about 0.02 SECONDS 'younger'.", n_at=39.2),
    dict(id="worm", s=46.0, e=53.0, bg_fn=bg_space, clock="THE PAST", props=worm_props,
         narr="Going BACK? In WORMHOLE ideas, you can't go back before the machine is SWITCHED ON.",
         n_at=46.2),
    dict(id="yet", s=53.0, e=TW, bg_fn=bg_lab, clock="SO...", props=yet_props, char="kid", pos=KID_L,
         look=(1, 0), narr="So an empty party might just mean: nobody has BUILT one YET.", n_at=53.2,
         say="Hurry UP!", say_at=56.5, pitch=480),
    dict(id="twist", s=TW, e=67.5, bg_fn=bg_warm, clock="PLOT TWIST", props=twist_props, twist=True,
         narr="Twist: his 2018 memorial ALSO invited time travellers, born as late as 2038!",
         n_at=TW + 0.2, narr_y=1560),
    dict(id="outro", s=67.5, e=72.5),
]

def intro_extra(frame, d, T):
    if T >= 1.9:
        p = min(ease_back((T - 1.9) / 0.4), 1.2)
        spr = E.draw_char("rocket", max(2, int(280 * p)), T, 0.0, False, (0, 0), 1)
        comp(frame, spr, 540 - spr.width / 2, 1400 - spr.height / 2 + 10 * math.sin(T * 2))

cfg = dict(
    total=72.5, scenes=S,
    intro=dict(lines=[
        (title([("WHAT IF", YEL)], 220), 560, 0.2, "pop"),
        (title([("YOU MET A", WHITE)], 120), 770, 0.75, "right"),
        (title([("TIME TRAVELLER?", YEL)], 130), 915, 1.05, "left"),
    ], extra=intro_extra),
    outro=dict(lines=[(title([("Which year would ", WHITE)], 92), 470, 0.15),
                      (title([("YOU visit?", YEL)], 110), 600, 0.45)],
               row=[("kid", 1), ("rocket", 1), ("uncle", "hat"), ("earth", 0), ("moon", 1)]),
    music=[dict(t0=0.2, t1=4.0, drums=False), dict(t0=4.0, t1=18.0, melody=True),
           dict(t0=18.0, t1=32.0, minor=True), dict(t0=32.0, t1=TW - 0.15, melody=True),
           dict(t0=TW + 2.5, t1=72.5, melody=True)],
    drones=[dict(t0=46.0, dur=7.0, g=0.15)],
    fx=[("cheer", 5.0, 0.2), ("pop", 6.0, 0.3), ("tick", 19.0, 0.3), ("tick", 20.0, 0.3), ("tick", 21.0, 0.3),
        ("tick", 22.0, 0.3), ("crowd", 26.0, 0.12, dict(dd=3.0)), ("whoosh", 40.0, 0.3), ("rumble", 47.0, 0.25),
        ("click", 56.0, 0.3), ("ding", 64.5, 0.15)],
)

if __name__ == "__main__":
    E.main(cfg, "what_if_you_met_a_time_traveller")
