# THE LOCAL NBA BROADCASTS' openings, a team at a time: each off stills of last
# season's own (project files threads/broadcast-opens, L1 to L4.jpg; art,
# locals_art.py). Their picture of the two teams is the matchup bar each has in
# team-info.json already, over the home city, the way they put it up; the ones
# that had none get theirs here (GSW, PHI, SAC; LAL, UTA, WAS). No title of
# DAL's, LAL's, PHO's, POR's or UTA's has been seen, so none is made up.
from olib import *

T = mv
BLK, WIDE = woff("LO Block", "Archivo:wdth,wght@125,900"), woff("LO Wide", "Archivo:wdth,wght@112,800")
COND, CONDM = woff("LO Cond", "Barlow Condensed:wght@700"), woff("LO Cond Medium", "Barlow Condensed:wght@500")
HUM, HUMS = woff("LO Sans Bold", "Open Sans:wght@700"), woff("LO Sans Semi", "Open Sans:wght@600")
n = lambda f: f["name"]
SD = (("away", -1), ("home", 1))
OVER = {"over": "city"}
END = 9000  # (the last picture keeps drifting this long: it holds till the doors)


def shot(t0, t1, a, b, ease="linear", more=()):
    """In the picture from t0 to t1 only, going from a to b (more: stops on the way)."""
    ms = [(0, {**a, "opacity": 0}), (t0 - 1, {**a, "opacity": 0})] if t0 else []
    ms += [(t0, {"opacity": 1, **a, "ease": ease}), *[(t, {"opacity": 1, **m}) for t, m in more], (t1 - 1 if t1 else END, {"opacity": 1, **b})]
    if t1:
        ms.append((t1, {**b, "opacity": 0}))
    return mv(*ms)


def full(name, how, grow=0, **k):
    return img(name, -grow * 16, -grow * 9, W + grow * 32, H + grow * 18, bleeds=True, in_=how, **k)


def land(name, cx, cy, w, h, t, frm, rest, land_=560, **k):
    """A thing flying in to its place, then turning there a little."""
    return img(name, cx - w / 2, cy - h / 2, w, h, fit="contain", bleeds=True, in_=T((0, {**frm, "opacity": 0}), (t, {**frm, "opacity": 0}), (t + 60, {**frm, "opacity": 1, "ease": E}), (t + land_, {"opacity": 1, "scale": 1, "x": 0, "y": 0, **{a: -b for a, b in rest.items()}, "ease": "linear"}), (END, {"scale": 1.05, **rest})), **k)


flash = lambda t, ms=260, c="#fff", o=.8: P("box", -400, -300, 2720, 1680, background=c, bleeds=True, in_=T((0, {"opacity": 0}), (t - 60, {"opacity": 0}), (t, {"opacity": o, "ease": "ease-out"}), (t + ms, {"opacity": 0})))

# ---- The nine made alike by DAZN's makers: the name over and over on the
# team's color; a wall of panels, a black ball across it; the flag inside a
# ring of steel cut by one line of light, the mark on its plate.
DZ = {"CHO": ("CHARLOTTE", "HORNETS", "#00788c"), "IND": ("INDIANA", "PACERS", "#002d62"), "LAC": ("LOS ANGELES", "CLIPPERS", "#0c2340"), "MEM": ("MEMPHIS", "GRIZZLIES", "#5d76a9"), "MIL": ("MILWAUKEE", "BUCKS", "#00471b"), "MIN": ("MINNESOTA", "TIMBERWOLVES", "#236192"), "OKC": ("OKLAHOMA CITY", "THUNDER", "#007ac1"), "ORL": ("ORLANDO", "MAGIC", "#0077c0"), "SAS": ("SAN ANTONIO", "SPURS", "#2b2f33")}
a, b = 1000, 1900
for t, (city, name, c) in DZ.items():
    k = t.lower(); flag, m = f"dz-{k}-cloth", f"dz-{k}"
    words, rows = [], ((-3, 74), (-2, 96), (-1, 128), (0, 190), (1, 128), (2, 96), (3, 74)); at = {-3: 96, -2: 196, -1: 320, 0: 482, 1: 676, 2: 822, 3: 940}
    for j, z in rows:
        s_ = 1 if j % 2 == 0 else -1; q = abs(j) * 55
        words.append(txt(name if j else name, 160, at[j] - z * .06, 1600, z, z, "LO Block", squeeze=.4, bleeds=True, in_=T((0, {"opacity": 0, "x": s_ * 900, "scaleY": .2}), (60 + q, {"opacity": 0, "x": s_ * 900, "scaleY": .2, "ease": E}), (420 + q, {"opacity": 1 if j == 0 else .92, "x": 0, "scaleY": 1, "ease": "linear"}), (a - 1, {"opacity": 1 if j == 0 else .92, "x": -s_ * 46, "scaleY": 1.06}), (a, {"opacity": 0}))))
    words.append(txt(city, 560, 446, 800, 40, 34, "LO Wide", spacing=16, bleeds=True, in_=T((0, {"opacity": 0}), (380, {"opacity": 0}), (520, {"opacity": 1}), (a - 1, {"opacity": 1}), (a, {"opacity": 0}))))
    title = scene([
        full(flag, shot(0, a, {"scale": 2.5, "turn": 8}, {"scale": 2.1, "turn": 3}), 5),
        P("box", -400, -300, 2720, 1680, background=f"radial-gradient(60% 60% at 50% 50%, color-mix(in srgb, {c} 55%, transparent), color-mix(in srgb, {c} 20%, #000))", bleeds=True, in_=shot(0, a, {}, {})),
        *words,
        # the wall of panels
        full(flag, shot(a, b, {"scale": 1.6, "x": 420, "y": -120}, {"scale": 1.45, "x": 300, "y": -90}), 4),
        img("dz-lines", -300, -160, 1130, 850, fit="cover", bleeds=True, in_=shot(a, b, {"x": -220}, {"x": 0}, E)),
        P("box", -300, 690, 1130, 700, background=f"color-mix(in srgb, {c} 30%, #000)", bleeds=True, in_=shot(a, b, {"y": 420}, {"y": 0}, E)),
        img(m, -40, 610, 820, 620, fit="contain", bleeds=True, in_=shot(a, b, {"y": 460, "scale": 1.25}, {"y": 0, "scale": 1.25}, E)),
        P("box", 826, -300, 10, 1700, background="#f4f6f8", bleeds=True, in_=shot(a, b, {"scaleY": 0}, {"scaleY": 1}, E)),
        P("box", -400, 684, 1230, 10, background="#f4f6f8", bleeds=True, in_=shot(a, b, {"scaleX": 0}, {"scaleX": 1}, E)),
        img("esp-ball-black", 800, 90, 880, 880, bleeds=True, in_=shot(a, b, {"x": 980, "y": 260, "scale": 1.35, "turn": 210}, {"x": -70, "y": 0, "scale": 1, "turn": -40}, "cubic-bezier(.2,.75,.4,1)")),
        # the ring and the mark
        full(flag, shot(b, 0, {"scale": 1.34}, {"scale": 1.0}, E, [(b + 800, {"scale": 1.12, "ease": "linear"})]), 5),
        P("box", -400, -300, 2720, 1680, background="radial-gradient(42% 48% at 50% 50%, rgba(0,0,0,0) 45%, rgba(0,0,0,.6))", bleeds=True, in_=shot(b, 0, {}, {})),
        *[img("dz-ring", 960 - 900, 540 - 900, 1800, 1800, bleeds=True, clip=cl, in_=shot(b, 0, {"x": d, "turn": d / 30}, {"x": 0, "turn": -d / 100}, E, [(b + 560, {"x": 0, "turn": 0, "ease": "linear"})])) for cl, d in (("inset(0 0 50.3% 0)", -700), ("inset(50.3% 0 0 0)", 700))],
        P("box", -400, 536, 2720, 5, background="linear-gradient(90deg, rgba(255,255,255,0), #fff 30%, #fff 70%, rgba(255,255,255,0))", shadow="0 0 18px rgba(255,255,255,.9)", bleeds=True, in_=T((0, {"opacity": 0, "scaleX": 0}), (b + 60, {"opacity": 0, "scaleX": 0}), (b + 61, {"opacity": 1, "scaleX": 0, "ease": E}), (b + 520, {"scaleX": 1, "ease": "linear"}), (END, {"scaleX": 1, "opacity": .7}))),
        land("dz-plate", 960, 540, 760, 760, b + 140, {"scale": .2, "swing": 90}, {"swing": 0}),
        land(m, 960, 540, 900, 760, b + 280, {"scale": 2.7, "swing": -70, "y": -60}, {"swing": 12}),
        flash(a, 200, "#fff", .5), flash(b, 260, "#fff", .75),
    ], ms=3700, background="#000", font="LO Block", fonts=[BLK, WIDE])
    save(f"local-{k}", {"open": {"title": title, **OVER}})

# ---- NBC Sports' four: what is on the fan's wall up close, then all of it,
# the team's mark in the middle and the peacock's under it. The two marks come
# up over the city with the peacock's between.
NS = {"BOS": ("ns-bos-neon", 1, None), "GSW": ("ns-gsw-neon", 1, None), "PHI": ("ns-phi-plates", 0, None), "SAC": ("ns-sac-letters", 0, "#dfe0e6")}
nsbar = lambda k: {"width": W, "height": 620, "span": 1, "bottom": 0, "place": "center", "pieces": [
    *[P("logo", 960 + w * 500 - 220, 70, 440, 440, side=s, shadow="3px 2px 0 #cfd3d8, 6px 4px 0 #a3a8af, 9px 6px 0 #7d828a, 0 16px 22px rgba(0,0,0,.5)", in_=T((0, {"opacity": 0, "scale": .4, "swing": w * 80, "ease": E}), (120, {"opacity": 1}), (620, {"scale": 1, "swing": w * 10, "ease": "linear"}), (5000, {"swing": -w * 10})), out=gone(0, 260, scale=.7)) for s, w in SD],
    img(f"ns-{k}-mark", 960 - 280, 190, 560, 190, fit="contain", in_=late(260, 640, {"scale": .4, "opacity": 0}), out=gone(0, 220)),
], "out": gone(0, 300)}
c = 1500
for t, (first, neon, bg) in NS.items():
    k = t.lower()
    lead = [full(first, shot(0, c, {"scale": 1.9, "x": 420, "y": 90, "turn": -5}, {"scale": 1.18, "x": -60, "y": 0, "turn": 0}, "cubic-bezier(.2,.6,.5,1)"), 6)] if first != "ns-sac-letters" else [
        P("box", -400, -300, 2720, 1680, background="linear-gradient(180deg, #eceef3, #c3c6cf)", bleeds=True, in_=shot(0, c, {}, {})),
        img(first, -900, -60, 3720, 1190, bleeds=True, in_=shot(0, c, {"x": 1100, "scale": 1.1}, {"x": -760, "scale": 1.0}, "cubic-bezier(.3,.3,.5,1)"))]
    if neon:
        # (a tube lights: dark, a flicker, on)
        lead.append(P("box", -400, -300, 2720, 1680, background="#05070c", bleeds=True, in_=T((0, {"opacity": .85}), (90, {"opacity": .85}), (91, {"opacity": .2}), (150, {"opacity": .2}), (151, {"opacity": .75}), (240, {"opacity": .75}), (241, {"opacity": .1}), (300, {"opacity": .4}), (380, {"opacity": 0}))))
    title = scene([*lead,
        full(f"ns-{k}", shot(c, 0, {"scale": 2.1, "x": -300, "y": 160, "turn": 4}, {"scale": 1.0}, E, [(c + 800, {"scale": 1.05, "x": 0, "y": 0, "turn": 0, "ease": "linear"})])),
        land(f"ns-{k}-logo", 960, 390, 760, 640, c + 180, {"scale": 2.4, "swing": -60}, {"swing": 8}),
        land(f"ns-{k}-mark", 960, 860, 720, 270, c + 480, {"scale": .6, "y": 160}, {"swing": 0}, 460),
        flash(c, 200, "#fff", .5),
    ], ms=3300, background="#05070c")
    save(f"local-{k}", {"open": {"title": title, **OVER}, **({} if t == "BOS" else {"matchup": nsbar(k)})})

# ---- Atlanta and New Orleans
atl = scene([
    full("gr-atl", shot(0, 0, {"scale": 2.2, "turn": -10}, {"scale": 1.0}, E, [(900, {"scale": 1.06, "turn": 0, "ease": "linear"})])),
    img("gr-atl-logo", 960 - 420, 400 - 420, 840, 840, fit="contain", bleeds=True, in_=T((0, {"opacity": 1, "scale": 3.6, "swing": 44, "turn": 10, "x": 160, "y": 260, "ease": "linear"}), (1100, {"scale": 3.0, "swing": -20, "turn": 3, "x": 60, "y": 180, "ease": E}), (1750, {"scale": 1, "swing": -8, "turn": 0, "x": 0, "y": 0, "ease": "linear"}), (END, {"swing": 10, "scale": 1.04}))),
    img("gr-atl-word", 960 - 360, 868, 720, 110, fit="contain", bleeds=True, in_=late(1650, 2100, {"y": 90, "opacity": 0})),
], ms=3300, background="#d9dbde")
save("local-atl", {"open": {"title": atl, **OVER}})
c = 1400
nop = scene([
    full("gr-nop-floor", shot(0, c, {"scale": 2.1, "turn": 50}, {"scale": 1.12, "turn": 4}, "cubic-bezier(.2,.6,.5,1)"), 12),
    img("gr-nop-logo", 960 - 200, 540 - 200, 400, 400, fit="contain", bleeds=True, in_=shot(0, c, {"scale": 1.9, "turn": 50}, {"scale": .95, "turn": 4}, "cubic-bezier(.2,.6,.5,1)")),
    full("gr-nop", shot(c, 0, {"scale": 1.7}, {"scale": 1.0}, E, [(c + 800, {"scale": 1.06, "ease": "linear"})])),
    land("gr-nop-logo", 960, 400, 1440, 700, c + 60, {"scale": 2.6, "swing": 40, "y": 100}, {"swing": 8}, 700),
    img("gr-nop-word", 960 - 380, 850, 760, 160, fit="contain", bleeds=True, in_=late(c + 560, c + 1000, {"y": 90, "opacity": 0})),
    flash(c, 220, "#fff", .7),
], ms=3300, background="#e8e4dc")
save("local-nop", {"open": {"title": nop}})

# ---- One at a time
save("local-brk", {"open": {"title": scene([
    full("brk-street", shot(0, 0, {"scale": 1.9, "y": -60}, {"scale": 1.0}, "cubic-bezier(.15,.7,.3,1)", [(1500, {"scale": 1.1, "y": 0, "ease": "linear"})])),
    P("box", 700, 905, 520, 60, background="radial-gradient(50% 50% at 50% 50%, rgba(0,0,0,.65), rgba(0,0,0,0))", bleeds=True, in_=T((0, {"opacity": 0, "scale": .5}), (500, {"opacity": 0, "scale": .5}), (1500, {"opacity": 1, "scale": 1}))),
    img("brk-ball", 960 - 330, 440 - 330, 660, 660, bleeds=True, in_=T((0, {"opacity": 1, "scale": .02, "y": 330, "swing": -400, "ease": "cubic-bezier(.3,.5,.3,1)"}), (1500, {"scale": 1, "y": 0, "swing": -14, "ease": "linear"}), (END, {"swing": 14, "scale": 1.05}))),
    img("brk-yes", 960 - 145, 800, 290, 145, bleeds=True, in_=late(1500, 1900, {"y": 120, "scale": .7, "opacity": 0})),
], ms=3300, background="#1c1417")}})

c = 1300
save("local-chi", {"open": {"title": scene([
    full("chi-wood", shot(0, c, {"scale": 1.5, "turn": 14}, {"scale": 1.08, "turn": -2}, "cubic-bezier(.15,.7,.4,1)"), 6),
    img("chi-mark", 960 - 330, 540 - 410, 660, 820, bleeds=True, in_=T((0, {"opacity": 0, "scale": 2.6, "turn": -20}), (100, {"opacity": 0, "scale": 2.6, "turn": -20}), (140, {"opacity": 1, "scale": 2.4, "turn": -18, "ease": E}), (560, {"scale": 1, "turn": 0, "ease": "linear"}), (c - 1, {"scale": 1.05, "turn": 0, "opacity": 1}), (c, {"opacity": 0}))),
    full("chi-city", shot(c, 0, {"scale": 2.4, "turn": 16}, {"scale": 1.0}, E, [(c + 800, {"scale": 1.08, "turn": 0, "ease": "linear"})])),
    land("chi-bull", 960, 540, 980, 860, c + 160, {"scale": 3, "y": 120, "swing": 50}, {"swing": 9}, 620),
    flash(c, 220, "#ff4a68", .8),
], ms=3400, background="#7d0f29"), **OVER}})

save("local-cle", {"open": {"title": scene([
    P("box", -400, -300, 2720, 1680, background="#1a0209", bleeds=True),
    full("cle-burst", T((0, {"opacity": 0, "scale": 1.0}), (100, {"opacity": 1, "scale": 1.05, "ease": "ease-in"}), (900, {"scale": 2.5, "opacity": 1}), (1100, {"scale": 3.1, "opacity": 0}))),
    full("cle-burst", T((0, {"opacity": 0, "scale": 1.0}), (700, {"opacity": 0, "scale": 1.0, "ease": "linear"}), (1050, {"opacity": 1, "scale": 1.01}), (END, {"scale": 1.2, "opacity": 1}))),
    img("cle-c", 960 - 420, 460 - 380, 840, 760, fit="contain", bleeds=True, in_=T((0, {"opacity": 1, "scale": 4.2, "swing": 200, "x": 500, "ease": "cubic-bezier(.2,.7,.3,1)"}), (1500, {"scale": 1, "swing": -16, "x": 0, "ease": "linear"}), (END, {"swing": 16, "scale": 1.04}))),
    flash(1330, 420, "radial-gradient(40% 50% at 50% 50%, #ffdca0, rgba(255,190,100,0))", .8),
], ms=3200, background="#1a0209")}})

save("local-den", {"open": {"title": scene([
    full("den-set", shot(0, 0, {"scale": 2.3, "x": -500, "y": 200, "turn": -8}, {"scale": 1.02}, E, [(1100, {"scale": 1.1, "x": 0, "y": 0, "turn": 0, "ease": "linear"})])),
    land("den-logo", 600, 520, 700, 700, 500, {"scale": 2.6, "swing": -160, "x": -400}, {"swing": 14}, 850),
    img("den-word", 972, 320, 690, 431, bleeds=True, in_=late(1000, 1500, {"x": 900, "opacity": 1})),
    P("box", 900, 200, 160, 760, background="linear-gradient(90deg, rgba(255,255,255,0), rgba(255,255,255,.55), rgba(255,255,255,0))", bleeds=True, in_=T((0, {"opacity": 0}), (1550, {"opacity": 0, "x": 0, "turn": 12}), (1600, {"opacity": 1, "x": 0, "turn": 12}), (2150, {"opacity": 0, "x": 900, "turn": 12}))),
], ms=3200, background="#0c2141")}})

c = 1450
save("local-det", {"open": {"title": scene([
    full("det-hall", shot(0, c, {"scale": 1.35}, {"scale": 1.08}), 4),
    img("det-scripps", 960 - 800, 300, 1600, 480, bleeds=True, in_=T((0, {"opacity": 0, "scale": 1.3}), (120, {"opacity": .9}), (170, {"opacity": .15}), (240, {"opacity": .9}), (300, {"opacity": .4}), (360, {"opacity": 1, "scale": 1.12, "ease": "linear"}), (c - 1, {"opacity": 1, "scale": 1.0}), (c, {"opacity": 0}))),
    img("det-scripps", 960 - 800, 740, 1600, 300, bleeds=True, in_=T((0, {"opacity": 0, "scaleY": -1}), (360, {"opacity": 0, "scaleY": -1}), (500, {"opacity": .22, "scaleY": -1}), (c - 1, {"opacity": .22, "scaleY": -1}), (c, {"opacity": 0, "scaleY": -1}))),
    full("det-set", shot(c, 0, {"scale": 1.8, "y": 120}, {"scale": 1.0}, E, [(c + 900, {"scale": 1.07, "y": 0, "ease": "linear"})])),
    P("box", 640, 846, 640, 90, background="radial-gradient(50% 50% at 50% 50%, rgba(255,60,90,.55), rgba(255,60,90,0))", bleeds=True, in_=fade(c + 700, 400)),
    land("det-logo", 960, 440, 740, 740, c + 80, {"scale": 3.2, "swing": 150, "x": 300}, {"swing": 12}, 900),
    flash(c, 240, "#9fd8ff", .8),
], ms=3500, background="#04060f")}})

c = 1400
save("local-hou", {"open": {"title": scene([
    full("hou-steel", shot(0, c, {"scale": 1.6, "x": -160}, {"scale": 1.25, "x": 120}), 4),
    img("hou-r", 960 - 560, 540 - 700, 1120, 1400, fit="contain", bleeds=True, in_=shot(0, c, {"scale": 1.9, "turn": 24, "swing": 50, "x": -300, "y": 260}, {"scale": 1.12, "turn": 9, "swing": -6, "x": 30, "y": -10}, "cubic-bezier(.2,.6,.4,1)")),
    P("box", -400, -300, 2720, 1680, background="#050303", bleeds=True, in_=shot(c, 0, {}, {})),
    P("box", 960 - 430, 540 - 430, 860, 860, radius=999, border="5px solid #c4142f", clip="polygon(0 0, 76% 0, 50% 50%, 100% 72%, 100% 100%, 24% 100%, 50% 50%, 0 34%)", shadow="0 0 20px rgba(220,20,50,.6)", bleeds=True, in_=T((0, {"opacity": 0, "scale": .3, "turn": -200}), (c, {"opacity": 0, "scale": .3, "turn": -200}), (c + 40, {"opacity": 1, "ease": E}), (c + 900, {"scale": 1, "turn": 0, "ease": "linear"}), (END, {"turn": 70, "scale": 1.03}))),
    *[img("hou-word", 960 - 680, 540 - 97, 1360, 194, bleeds=True, in_=T((0, {"opacity": 0}), (c + 160, {"opacity": 0, "x": d * 260}), (c + 200, {"opacity": o, "x": d * 90}), (c + 260, {"opacity": o * .4, "x": -d * 60}), (c + 320, {"opacity": o, "x": d * 26, "ease": E}), (c + 560, {"opacity": 1 if d == 0 else 0, "x": 0, "ease": "linear"}), (END, {"scale": 1.05, "opacity": 1 if d == 0 else 0}))) for d, o in ((0, 1), (1, .6), (-1, .6))],
    flash(c, 160, "#ff2d4f", .7),
], ms=3200, background="#050303")}})

save("local-mia", {"open": {"title": scene([
    full("mia-night", shot(0, 0, {"scale": 2.4, "turn": -14, "x": 300}, {"scale": 1.04}, E, [(1200, {"scale": 1.14, "turn": 0, "x": 0, "ease": "linear"})])),
    *[P("box", x, -300, 26, 1700, background="linear-gradient(90deg, rgba(255,170,30,0), #ffd36a, rgba(255,170,30,0))", bleeds=True, in_=T((0, {"opacity": 0, "x": d, "turn": q}), (t, {"opacity": 0, "x": d, "turn": q}), (t + 60, {"opacity": .9, "x": d, "turn": q, "ease": "ease-out"}), (t + 620, {"opacity": 0, "x": -d, "turn": q}))) for x, d, q, t in ((960, -1300, 24, 60), (960, 1300, 32, 260), (960, -1200, -20, 480))],
    P("box", 954, 180, 8, 720, background="linear-gradient(180deg, rgba(255,80,60,0), #ffc8b8, rgba(255,80,60,0))", shadow="0 0 24px #ff3a20", bleeds=True, in_=T((0, {"opacity": 0, "scaleY": 0}), (760, {"opacity": 0, "scaleY": 0}), (761, {"opacity": 1, "scaleY": 0, "ease": E}), (1200, {"scaleY": 1}))),
    img("mia-ten", 560 - 280, 520 - 314, 560, 628, bleeds=True, in_=late(820, 1400, {"x": -700, "swing": 70, "opacity": 0})),
    P("box", 1370 - 330, 530 - 330, 660, 660, radius=999, background="radial-gradient(50% 50% at 45% 40%, #45100a, #160403 70%, #050101)", shadow="0 0 60px rgba(255,60,20,.35)", bleeds=True, in_=late(820, 1400, {"x": 700, "scale": .6, "opacity": 0})),
    img("mia-neon", 1370 - 300, 530 - 306, 600, 612, bleeds=True, in_=T((0, {"opacity": 0}), (1380, {"opacity": 0}), (1420, {"opacity": 1}), (1480, {"opacity": .2}), (1560, {"opacity": 1}), (1610, {"opacity": .45}), (1680, {"opacity": 1}))),
], ms=3300, background="#0a0302"), **OVER}})

row = lambda name, y, a_, b_: img(name, -640, y, 3200, 470, bleeds=True, in_=T((0, {"x": a_, "ease": "cubic-bezier(.1,.7,.3,1)"}), (900, {"x": -b_, "ease": "linear"}), (END, {"x": b_})))
save("local-nyk", {"open": {"title": scene([
    P("box", -400, -300, 2720, 1680, background="linear-gradient(180deg, #1f4ba0, #1a4194)", bleeds=True),
    row("nyk-new", 0, -760, 40), row("nyk-york", 610, 760, -40),
    P("box", 640, -300, 640, 1700, background="#020203", bleeds=True, in_=T((0, {"scaleX": 0}), (300, {"scaleX": 0, "ease": "cubic-bezier(.7,0,.2,1)"}), (900, {"scaleX": 1}))),
    img("nyk-bits", 270, 510, 1380, 71, bleeds=True, in_=fade(900, 260)),
    P("box", 640, 180, 640, 720, background="radial-gradient(50% 50% at 50% 50%, rgba(245,132,38,.34), rgba(245,132,38,0))", bleeds=True, in_=T((0, {"opacity": 0}), (980, {"opacity": 0, "ease": E}), (1500, {"opacity": 1}))),
    img("nyk-logo", 960 - 260, 540 - 220, 520, 440, fit="contain", bleeds=True, in_=T((0, {"opacity": 0, "scale": 1.5}), (900, {"opacity": 0, "scale": 1.5}), (980, {"opacity": .9}), (1040, {"opacity": .2}), (1140, {"opacity": 1, "ease": E}), (1500, {"scale": 1, "ease": "linear"}), (END, {"scale": 1.06}))),
], ms=3100, background="#1d4599")}})

c = 1000
save("local-tor", {"open": {"title": scene([
    # (cut out and stuck down, a frame at a time)
    *[full("tor-paper", shot(t0, t1, {"scale": s_, "turn": q}, {"scale": s_ + .04, "turn": q}), 6) for t0, t1, s_, q in ((0, 160, 2.6, 160), (160, 320, 1.9, -20), (320, 480, 2.4, 190), (480, 0, 1.0, 0))],
    *[P("text", x, y, 560, 420, text=s_, size=400, font="LO Block", color=col, align="center", bleeds=True, in_=shot(t0, t1, {"turn": q, "scale": 1.1}, {"turn": q, "scale": 1.14})) for s_, x, y, q, col, t0, t1 in (("T", 180, 80, -9, "#efefec", 90, 600), ("O", 700, 420, 7, "#c8102e", 170, 660), ("R", 1200, 120, -5, "#efefec", 250, 720))],
    land("tor-emblem", 960, 540, 900, 768, 640, {"scale": 2.4, "turn": -30}, {"turn": 0}, 460),
    flash(640, 140, "#fff", .8),
], ms=2900, background="#1b1b1c", font="LO Block", fonts=[BLK])}})

# (Washington's own bar: the two teams' letters on their colors.)
was = {"width": W, "height": 470, "span": .92, "place": "center", "bottom": .03, "font": "LO Block", "fonts": [BLK, WIDE], "pieces": [
    P("box", 60, 0, 960, 300, background="away0", clip="polygon(0 0, 100% 0, 84% 100%, 0 100%)", in_=late(0, 420, {"x": -1400})),
    P("box", 900, 0, 960, 300, background="home0", clip="polygon(16% 0, 100% 0, 100% 100%, 0 100%)", in_=late(0, 420, {"x": 1400})),
    P("box", 852, 0, 216, 300, background="#10234f", clip="polygon(56% 0, 100% 0, 44% 100%, 0 100%)", in_=late(300, 560, {"scaleY": 0})),
    *[txt("{abbrev}", 960 + w * 460 - 350, 0, 700, 300, 300, "LO Block", side=s, color=f"{s}1", upper=True, squeeze=.6, in_=late(260, 620, {"y": 60, "opacity": 0})) for s, w in SD],
    P("box", 60, 300, 1800, 110, background="#0d1c40", in_=late(200, 520, {"scaleX": 0})),
    txt("{name}", 90, 304, 560, 102, 72, "LO Wide", side="away", align="left", upper=True, squeeze=.6, in_=fade(520, 240)),
    txt("{name}", 1270, 304, 560, 102, 72, "LO Wide", side="home", align="right", upper=True, squeeze=.6, in_=fade(520, 240)),
    P("box", 670, 300, 580, 110, background="#1b4fc4", in_=late(420, 700, {"scaleY": 0})),
    txt("{arena}", 690, 306, 540, 58, 44, "LO Wide", upper=True, squeeze=.6, in_=fade(640, 220)),
    txt("{city}, {state}", 690, 360, 540, 40, 26, "LO Wide", upper=True, spacing=3, squeeze=.6, in_=fade(700, 220)),
], "out": gone(0, 300)}
save("local-was", {"open": {"title": scene([
    full("was-floor", shot(0, 0, {"scale": 2.6, "y": 500}, {"scale": 1.02}, E, [(1200, {"scale": 1.1, "y": 0, "ease": "linear"})])),
    P("box", 700, 300, 520, 520, radius=999, background="radial-gradient(50% 50% at 50% 50%, rgba(10,14,40,.6), rgba(10,14,40,0))", bleeds=True, in_=T((0, {"opacity": 0, "scale": 2}), (700, {"opacity": 0, "scale": 2, "ease": E}), (1240, {"opacity": 1, "scale": 1.3}))),
    land("was-logo", 960, 500, 720, 720, 640, {"scale": 3.4, "turn": 50}, {"turn": 3}, 600),
    P("box", -400, -300, 2720, 1680, background="radial-gradient(30% 34% at 50% 47%, rgba(255,255,255,0) 60%, rgba(255,255,255,.8) 80%, rgba(255,255,255,0) 100%)", bleeds=True, in_=T((0, {"opacity": 0, "scale": .6}), (1140, {"opacity": 0, "scale": .6}), (1180, {"opacity": .9, "scale": .8, "ease": E}), (1800, {"opacity": 0, "scale": 2.6}))),
], ms=3200, background="#1c3a85"), **OVER}, "matchup": was})

# ---- Bars alone: the Lakers' gray strip, Utah's black one
strip = lambda y, h, t=0: dict(in_=T((0, {"scaleX": 0}), *([(t, {"scaleX": 0, "ease": E})] if t else []), (t + 420, {"scaleX": 1})))
save("local-lal", {"open": OVER, "matchup": {"width": 1500, "height": 150, "span": .72, "place": "center", "bottom": .075, "font": "LO Sans Bold", "fonts": [HUM, HUMS], "pieces": [
    P("box", 0, 0, 1500, 150, background="linear-gradient(180deg, #55585c, #2a2c2f 45%, #1b1c1e)", border="4px solid #9a9ea3", shadow="0 10px 24px rgba(0,0,0,.5)", **strip(0, 150)),
    *[P("box", x, 8, 292, 134, background=f"linear-gradient(180deg, color-mix(in srgb, {s}0 82%, #fff), {s}0 50%, color-mix(in srgb, {s}0 70%, #000))", in_=late(260, 520, {"scaleY": 0})) for s, x in (("away", 8), ("home", 1200))],
    *[P("logo", x, 14, 252, 122, side=s, shadow="0 3px 6px rgba(0,0,0,.5)", in_=late(400, 700, {"scale": .4, "opacity": 0})) for s, x in (("away", 28), ("home", 1220))],
    txt("{away.name} |VS| {home.name}", 320, 12, 860, 76, 58, "LO Sans Bold", upper=True, sub=44, squeeze=.5, in_=fade(480, 240)),
    txt("{arena}", 320, 84, 860, 54, 40, "LO Sans Semi", upper=True, squeeze=.6, in_=fade(580, 240)),
], "out": gone(0, 280)}})
save("local-uta", {"open": OVER, "matchup": {"width": 1560, "height": 150, "span": .78, "place": "center", "bottom": .06, "font": "LO Sans Bold", "fonts": [HUM, HUMS], "pieces": [
    P("box", 0, 0, 1560, 150, background="#0a0a0b", border="5px solid #b9bcc0", shadow="0 10px 24px rgba(0,0,0,.5)", **strip(0, 150)),
    *[P("box", x, 8, 402, 134, background=f"{s}0", in_=late(260, 520, {"scaleY": 0})) for s, x in (("away", 8), ("home", 1150))],
    *[P("logo", x, 6, 250, 138, side=s, in_=late(400, 700, {"scale": .4, "opacity": 0})) for s, x in (("away", 40), ("home", 1270))],
    txt("{rec}", 292, 92, 112, 46, 38, "LO Sans Bold", side="away", align="right", shadow="0 2px 4px #000", in_=fade(620, 220)),
    txt("{rec}", 1160, 92, 112, 46, 38, "LO Sans Bold", side="home", align="left", shadow="0 2px 4px #000", in_=fade(620, 220)),
    txt("{away.region} |AT| {home.region}", 424, 14, 712, 74, 58, "LO Sans Bold", sub=34, squeeze=.5, in_=fade(480, 240)),
    txt("{arena} - {city}", 424, 86, 712, 48, 34, "LO Sans Semi", squeeze=.5, in_=fade(580, 240)),
], "out": gone(0, 280)}})
