# THE TITLES of Dallas's, Phoenix's, Portland's and Utah's own broadcasts, seen
# on 12-28 (project files threads/lead-ins-1228/watched.md); art, four_art.py.
# Run after locals.py: added to its files, as straps.py is. (The Lakers' has
# none: it comes straight in on the front of the building.)
from olib import *
from olib import mv as T

END = 9000


def shot(t0, t1, a, b, ease="linear", more=()):
    ms = [(0, {**a, "opacity": 0}), (t0 - 1, {**a, "opacity": 0})] if t0 else []
    ms += [(t0, {"opacity": 1, **a, "ease": ease}), *[(t, {"opacity": 1, **m}) for t, m in more], (t1 - 1 if t1 else END, {"opacity": 1, **b})]
    return mv(*ms, *([(t1, {**b, "opacity": 0})] if t1 else []))


full = lambda name, how, g=0, **k: img(name, -g * 16, -g * 9, W + g * 32, H + g * 18, bleeds=True, in_=how, **k)
flash = lambda t, ms=240, c="#fff", o=.8: P("box", -400, -300, 2720, 1680, background=c, bleeds=True, in_=T((0, {"opacity": 0}), (t - 60, {"opacity": 0}), (t, {"opacity": o, "ease": "ease-out"}), (t + ms, {"opacity": 0})))


def land(name, cx, cy, w, h, t, frm, rest, ms=600):
    return img(name, cx - w / 2, cy - h / 2, w, h, fit="contain", bleeds=True, in_=T((0, {**frm, "opacity": 0}), (t, {**frm, "opacity": 0}), (t + 60, {**frm, "opacity": 1, "ease": E}), (t + ms, {"opacity": 1, "scale": 1, "x": 0, "y": 0, **{a: -b for a, b in rest.items()}, "ease": "linear"}), (END, {"scale": 1.05, **rest})))


glint = lambda t0, t1, x0, x1, w=150, c="rgba(210,230,255,.75)", turn=14: P("box", x0, -300, w, 1700, background=f"linear-gradient(90deg, rgba(255,255,255,0), {c}, rgba(255,255,255,0))", blend="screen", bleeds=True, in_=T((0, {"opacity": 0, "x": 0, "turn": turn}), (max(1, t0 - 1), {"opacity": 0, "x": 0, "turn": turn}), (t0 + 40, {"opacity": 1, "x": 0, "turn": turn}), (t1, {"opacity": 0, "x": x1 - x0, "turn": turn})))
TITLE = {}

# Dallas: a horse's head in brushed steel, close, light running along it; its
# name slanted across steel, two letters blue; the two of them on royal blue.
a, b = 1150, 1950
TITLE["DAL"] = scene([
    P("box", -400, -300, 2720, 1680, background="radial-gradient(60% 70% at 50% 50%, #10233f, #02060d)", bleeds=True, in_=shot(0, a, {}, {})),
    img("dal-horse", 960 - 900, 540 - 830, 1800, 1800, bleeds=True, in_=shot(0, a, {"scale": 1.35, "x": 420, "y": 210, "turn": -7}, {"scale": 1.12, "x": 60, "y": 120, "turn": 0}, "cubic-bezier(.2,.5,.5,1)")),
    glint(120, 760, -200, 1700), glint(560, 1140, 200, 1900, 60, "rgba(60,140,255,.9)"),
    full("dal-steel", shot(a, b, {"scale": 1.3, "x": -120}, {"scale": 1.2, "x": 90}), 5), P("box", -400, -300, 2720, 1680, background="linear-gradient(100deg, rgba(4,28,80,.72), rgba(8,60,150,.4) 60%, rgba(4,20,60,.75))", bleeds=True, in_=shot(a, b, {}, {})),
    img("dal-word", 960 - 1080, 540 - 302, 2160, 605, bleeds=True, in_=shot(a, b, {"x": 520, "scale": 1.12}, {"x": -110, "scale": 1.0}, "cubic-bezier(.1,.7,.3,1)")),
    full("dal-set", shot(b, 0, {"scale": 1.7, "y": 120}, {"scale": 1.02}, E, [(b + 800, {"scale": 1.08, "y": 0, "ease": "linear"})])),
    land("dal-horse", 960, 400, 640, 640, b + 60, {"scale": 2.8, "swing": -80, "y": 60}, {"swing": 9}, 700),
    land("dal-tv", 960, 830, 900, 230, b + 420, {"scale": .5, "y": 170}, {"swing": 0}, 520), glint(b + 900, b + 1500, 200, 1700, 110),
    flash(a, 180, "#7fb2ff", .7), flash(b, 260, "#cfe2ff", .85),
], ms=3500, background="#02060d")

# Phoenix: down a street at dusk, its towers edged in light, a small sun flying
# on ahead; then the mark stood in the plaza, lit orange from under.
c = 1500
TITLE["PHO"] = scene([
    full("pho-town", shot(0, 0, {"scale": 2.5, "x": -640, "y": 150, "turn": 11}, {"scale": 1.02}, "cubic-bezier(.35,.1,.3,1)", [(c, {"scale": 1.22, "x": 0, "y": 40, "turn": 0, "ease": "linear"})]), 3),
    P("box", 560, 90, 800, 560, background="radial-gradient(50% 50% at 50% 50%, rgba(255,140,40,.6), rgba(255,90,20,0))", bleeds=True, blend="screen", in_=T((0, {"opacity": 0, "scale": .3}), (c - 200, {"opacity": 0, "scale": .3, "ease": E}), (c + 400, {"opacity": 1, "scale": 1.5}))),
    P("box", 800, 480, 320, 34, background="linear-gradient(90deg, rgba(255,150,40,0), rgba(255,190,90,.95))", bleeds=True, in_=T((0, {"opacity": 0, "x": -1500, "y": 260, "turn": -14, "scaleX": 1}), (60, {"opacity": 1, "x": -1500, "y": 260, "turn": -14, "ease": "cubic-bezier(.2,.4,.5,1)"}), (c - 80, {"opacity": 1, "x": -190, "y": -40, "turn": -14, "scaleX": .7}), (c, {"opacity": 0, "x": -60, "y": -60, "turn": -14, "scaleX": .1}))),
    img("pho-ball", 960 - 170, 440 - 170, 340, 340, bleeds=True, in_=T((0, {"x": -1360, "y": 330, "scale": 1.7, "turn": -500, "ease": "cubic-bezier(.2,.4,.5,1)"}), (c - 60, {"opacity": 1, "x": 0, "y": 0, "scale": .6, "turn": 20, "ease": "ease-in"}), (c + 60, {"opacity": 0, "scale": 2.4}))),
    land("pho-logo", 960, 500, 800, 800, c, {"scale": .3, "swing": 90}, {"swing": 10}, 760),
    P("box", 560, 880, 800, 110, background="radial-gradient(50% 50% at 50% 50%, rgba(255,150,50,.85), rgba(255,110,30,0))", blend="screen", bleeds=True, in_=late(c + 300, c + 700, {"scaleX": 0, "opacity": 0})),
    flash(c, 340, "radial-gradient(45% 55% at 50% 44%, #ffe2b0, rgba(255,140,40,0))", .95),
], ms=3400, background="#12051f")

# Portland: the pinwheel drawn in light on black, red then white, a slice at a
# time; it comes on whole, and turns.
cut = [f"polygon({' ,'.join(f'{50 + 90 * x:.1f}% {50 + 90 * y:.1f}%' for x, y in ((0, 0), *[(__import__('math').cos(q), __import__('math').sin(q)) for q in ((k - .002) * .7854, (k + .5) * .7854, (k + 1.002) * .7854)]))})" for k in range(8)]
def drawn(name, t0, step, order):
    return [img(name, 960 - 500, 520 - 527, 1000, 1054, bleeds=True, clip=cut[k], in_=T((0, {"opacity": 0}), (t0 + i * step, {"opacity": 0}), (t0 + i * step + 40, {"opacity": 1}), (t0 + i * step + 90, {"opacity": .35}), (t0 + i * step + 170, {"opacity": 1}), (1900, {"opacity": 1}), (1901, {"opacity": 0}))) for i, k in enumerate(order)]
halo = lambda col, t: P("box", 260, -180, 1400, 1400, background=f"radial-gradient(50% 50% at 50% 50%, {col}, rgba(0,0,0,0))", bleeds=True, in_=T((0, {"opacity": 0}), (t, {"opacity": 0, "ease": E}), (t + 700, {"opacity": 1})))
TITLE["POR"] = scene([
    halo("rgba(200,12,30,.28)", 150), halo("rgba(210,225,255,.12)", 950),
    *drawn("por-red", 60, 115, (6, 5, 4, 3, 2, 1, 7)), *drawn("por-white", 950, 110, (2, 1, 0, 7, 6, 3, 5)),
    *[img(m, 960 - 500, 520 - 527, 1000, 1054, bleeds=True, in_=T((0, {"opacity": 0}), (1900, {"opacity": 0}), (1901, {"opacity": 1, "scale": 1.16, "swing": 0, "ease": E}), (2300, {"scale": 1, "swing": -8, "opacity": 1, "ease": "linear"}), (END, {"scale": 1.06, "swing": 26, "opacity": 1}))) for m in ("por-red", "por-white")],
    flash(1900, 420, "radial-gradient(40% 50% at 50% 48%, #fff, rgba(255,40,60,.4) 50%, rgba(0,0,0,0))", .9),
], ms=3400, background="#000")

# Utah: past a slab of rock, mountains cut in purple behind, to the note in
# white steel standing beside it.
TITLE["UTA"] = scene([
    full("uta-range", shot(0, 0, {"scale": 1.9, "x": 420, "y": -40}, {"scale": 1.02}, "cubic-bezier(.15,.7,.3,1)", [(1500, {"scale": 1.12, "x": 0, "y": 0, "ease": "linear"})]), 3),
    P("box", -400, -300, 2720, 1680, background="radial-gradient(55% 65% at 46% 45%, rgba(255,255,255,.35), rgba(60,20,120,.35))", bleeds=True),
    land("uta-note", 900, 520, 1160, 700, 260, {"scale": 2.1, "x": -1100, "swing": -70}, {"swing": 8}, 1250),
    img("uta-rock", 1330, 60, 650, 1125, bleeds=True, in_=T((0, {"x": -900, "scale": 2.2, "ease": "cubic-bezier(.15,.7,.3,1)"}), (1500, {"x": 60, "scale": 1, "ease": "linear"}), (END, {"x": 100, "scale": 1.05}))),
    P("box", 430, 850, 900, 80, background="radial-gradient(50% 50% at 50% 50%, rgba(25,8,60,.6), rgba(25,8,60,0))", bleeds=True, in_=fade(900, 500)), glint(1500, 2200, 200, 1500, 130, "rgba(255,255,255,.8)"),
], ms=3300, background="#2c1263")

for t, s in TITLE.items():
    f = f"{BB}/opens/local-{t.lower()}.json"
    d = json.load(open(f)) if os.path.exists(f) else {}
    d["open"] = {**d.get("open", {}), "title": s}
    save(f"local-{t.lower()}", d)
