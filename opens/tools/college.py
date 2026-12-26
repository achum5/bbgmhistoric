# FOX'S, CBS'S, BIG TEN NETWORK'S, NBC'S and TNT'S college openings, and MARCH
# MADNESS'S on its four: each off stills of last season's own (project files
# threads/broadcast-opens, C1.jpg and C2.jpg; their art, college_art.py).
# FOX: its sign on white boards laid slant in bands of blue and orange, a navy
# cut with HOOPS in outline. CBS: the arena's own board. Big Ten Network: a
# ragged wall of planks a side. NBC: two drums. TNT: a silver plate over the
# arena out of focus. March Madness: its floor painted white before walls of
# what a crowd shouts, the two names on a sheet of glass. Where no title of a
# network's has been seen, there is none: straight to its picture of the teams.
from olib import *

T = mv
SLAB = woff("CB Slab", "Graduate")
MONT8, MONT6 = woff("CB Mont ExtraBold", "Montserrat:wght@800"), woff("CB Mont SemiBold", "Montserrat:wght@600")
COND, CONDL, CONDI = woff("CB Cond Bold", "Barlow Condensed:wght@700"), woff("CB Cond Medium", "Barlow Condensed:wght@500"), woff("CB Cond Italic", "Barlow Condensed:ital,wght@1,600")
WIDE, WIDEM = woff("CB Wide ExtraBold", "Archivo:wdth,wght@112,800"), woff("CB Wide Medium", "Archivo:wdth,wght@106,500")
SAIR = woff("CB Heavy", "Saira:wdth,wght@80,900")
n = lambda f: f["name"]
ARENA = u("col-arena.webp")
SD = (("away", -1), ("home", 1))
EDGE = "2px 0 0 #fff, -2px 0 0 #fff, 0 2px 0 #fff, 0 -2px 0 #fff"
SOFT = "0 3px 10px rgba(0,0,0,.55)"


def low(pieces, top, **k):
    """The same picture's foot, as a bar over the arena: from `top` down."""
    return {"width": W, "height": H - top, "span": 1, "place": "center", "bottom": 0, **k, "pieces": [{**{a: b for a, b in p.items() if a != "bleeds"}, "y": r1(p["y"] - top)} for p in pieces]}


# ---- FOX
FF = [SLAB, MONT8]
cut, end = 1000, 1900
light = lambda x, y, w, h, c, t, d: P("box", x, y, w, h, background=c, radius=h, shadow=f"0 0 {16 if c == '#fff' else 0}px rgba(255,255,255,.8)", bleeds=True, in_=T((0, {"opacity": 0, "x": -d}), (t, {"opacity": 0, "x": -d, "ease": E}), (t + 40, {"opacity": 1}), (t + 700, {"opacity": 1, "x": 0, "ease": "linear"}), (end, {"opacity": 1, "x": d * .1}), (end + 1, {"opacity": 0})))
only = lambda t0, t1, *ms: T(*([(0, {**ms[0][1], "opacity": 0}), (t0 - 1, {**ms[0][1], "opacity": 0})] if t0 else []), *[(t, {"opacity": 1, **m}) for t, m in ms], (t1, {**{a: b for a, b in ms[-1][1].items() if a != "ease"}, "opacity": 0}))
fox_title = scene([
    img("fox-wall", -80, -45, 2080, 1170, bleeds=True, in_=only(0, cut, (0, {"scale": 2.4, "turn": -24, "ease": "cubic-bezier(.2,.6,.4,1)"}), (cut - 1, {"scale": 1.35, "turn": -6}))),
    img("fox-arcs2", 960 - 900, 540 - 900, 1800, 1800, bleeds=True, in_=only(0, cut, (0, {"scale": .2, "turn": -160, "ease": "cubic-bezier(.2,.6,.4,1)"}), (cut - 1, {"scale": 1.25, "turn": 40}))),
    P("box", -400, -300, 2720, 1680, background="#04305a", bleeds=True, in_=only(cut, end, (cut, {}), (end - 1, {}))),
    light(-300, 60, 1050, 14, "#fff", cut, -900), light(-300, 104, 720, 30, "#f7a64a", cut + 60, -900), light(260, -10, 190, 6, "#2fb7e8", cut + 120, -500), light(-100, 176, 560, 6, "#2fb7e8", cut + 40, -700),
    light(1180, 890, 1100, 14, "#fff", cut + 40, 900), light(1510, 834, 800, 30, "#f7a64a", cut + 90, 900), light(1470, 770, 700, 6, "#2fb7e8", cut + 20, 700), light(420, 1010, 330, 16, "#fff", cut + 140, 500),
    img("fox-hoops", 90, 240, 1740, 573, bleeds=True, in_=only(cut, end, (cut, {"scale": .5, "ease": E}), (cut + 420, {"scale": .98, "ease": "linear"}), (end - 1, {"scale": 1.04}))),
    img("fox-wall", -80, -45, 2080, 1170, bleeds=True, in_=T((0, {"opacity": 0}), (end - 1, {"opacity": 0, "scale": 1.5}), (end, {"opacity": 1, "scale": 1.5, "turn": 5, "ease": E}), (end + 900, {"scale": 1.06, "turn": 0, "ease": "linear"}), (4600, {"scale": 1.0}))),
    img("fox-arcs2", 960 - 700, 540 - 700, 1400, 1400, bleeds=True, in_=T((0, {"opacity": 0}), (end - 1, {"opacity": 0, "scale": 2.4, "turn": 100}), (end, {"opacity": 1, "scale": 2.4, "turn": 100, "ease": E}), (end + 900, {"scale": 1, "turn": 10, "ease": "linear"}), (4800, {"turn": -30, "scale": 1.04}))),
    img("fox-arcs1", 960 - 640, 540 - 640, 1280, 1280, bleeds=True, in_=T((0, {"opacity": 0}), (end - 1, {"opacity": 0, "scale": .3, "turn": -120}), (end, {"opacity": 1, "scale": .3, "turn": -120, "ease": E}), (end + 900, {"scale": 1, "turn": 0, "ease": "linear"}), (4800, {"turn": 44}))),
    img("fox-sign", 960 - 390, 540 - 390, 780, 780, bleeds=True, in_=T((0, {"opacity": 0}), (end + 120, {"opacity": 0, "scale": 3, "swing": -60}), (end + 180, {"opacity": 1, "scale": 2.6, "swing": -54, "ease": E}), (end + 760, {"scale": 1, "swing": -8, "ease": "linear"}), (4800, {"scale": 1.03, "swing": 6}))),
], ms=3900, background="#dfe5ea", font=n(SLAB), fonts=FF)

halves = lambda name, **k: [img(name, 0, 0, W, H, bleeds=True, clip=c, out=T((0, {"x": 0, "ease": EIN}), (430, {"x": d})), **k) for c, d in (("inset(0 49.95% 0 0)", -1500), ("inset(0 0 0 49.95%)", 1500))]
fh = halves("fox-wall")
for s, w in SD:
    cx = 960 + w * 470
    go = T((0, {"scale": 1, "x": 0, "opacity": 1, "ease": EIN}), (430, {"scale": 1.7, "x": w * 1200}))
    fh += [
        img("fox-arcs1", cx - 470, 420 - 470, 940, 940, bleeds=True, in_=T((0, {"opacity": 0, "scale": .3, "turn": -w * 160, "ease": E}), (120, {"opacity": 1}), (800, {"scale": 1, "turn": 0, "ease": "linear"}), (6000, {"turn": w * 60})), out=go),
        P("box", cx - 262, 420 - 262, 524, 524, radius=999, background=f"linear-gradient(160deg, {s}0, color-mix(in srgb, {s}0 60%, #000))", border="14px solid #f3f6f9", shadow="0 18px 40px rgba(8,25,50,.5)", bleeds=True, in_=late(80, 560, {"scale": .3, "opacity": 0}), out=go),
        P("logo", cx - 180, 420 - 180, 360, 360, side=s, shadow="0 6px 10px rgba(0,0,0,.4)", bleeds=True, in_=late(200, 700, {"scale": 2.2, "opacity": 0}), out=go),
        P("box", cx - 400, 748, 800, 132, background="#04305a", in_=T((0, {"scaleX": 0}), (480, {"scaleX": 0, "ease": E}), (820, {"scaleX": 1})), out=gone(0, 200)),
        P("box", cx - 400, 880, 800, 12, background=f"{s}0", in_=T((0, {"scaleX": 0}), (560, {"scaleX": 0, "ease": E}), (900, {"scaleX": 1})), out=gone(0, 200)),
        P("text", cx - 380, 752, 760, 124, side=s, text="{region}", size=92, font=n(SLAB), color="#fff", align="center", upper=True, squeeze=.5, sub=52, in_=mv((0, {"y": 130}), (660, {"y": 130, "ease": E}), (980, {"y": 0}), inside=True), out=gone(0, 160)),
        txt("{poll} {name}  {rec}", cx - 380, 900, 760, 50, 36, n(MONT8), side=s, color="#0b2f5c", upper=True, spacing=2, sub=30, squeeze=.6, in_=fade(900, 240), out=gone(0, 140)),
    ]
fh += [img("fox-sign", 960 - 150, 270, 300, 300, bleeds=True, in_=T((0, {"scale": 2.6, "y": 120, "ease": EIO}), (480, {"scale": 1, "y": 0})), out=gone(0, 260, scale=.5)),
       txt("{arena} - {city}, {state}", 460, 996, 1000, 46, 32, n(MONT8), color="#0b2f5c", upper=True, squeeze=.6, in_=fade(1000, 240), out=gone(0, 140))]
save("college-fox", {"open": {"title": fox_title, "hold": scene(fh, ms=3000, font=n(SLAB), fonts=FF)}})

# ---- CBS: the board hung over the floor, down into the picture
rows = []
for s, w in SD:
    x = 100 if s == "away" else 966; W2 = 854
    rad = "90px 0 0 26px / 300px 0 0 60px" if s == "away" else "0 90px 26px 0 / 0 300px 60px 0"
    rad2 = "0 0 0 110px / 0 0 0 230px" if s == "away" else "0 0 110px 0 / 0 0 230px 0"
    alt = f"{s}1"
    dn = lambda t: dict(in_=T((0, {"y": -1300}), (t, {"y": -1300, "ease": E}), (t + 620, {"y": 0})), out=T((0, {"y": 0, "scale": 1, "ease": EIN}), (430, {"y": -1300})))
    rows += [
        P("box", x, 196, W2, 500, radius=rad, background=f"linear-gradient(160deg, {s}0, color-mix(in srgb, {s}0 78%, #000))", **dn(60)),
        img("cbs-wood", x, 196, W2, 500, **dn(60)),
        P("logo", x + W2 / 2 - 230, 216, 460, 460, side=s, shadow=EDGE + ", 0 10px 16px rgba(0,0,0,.45)", in_=T((0, {"y": -1300, "scale": 1}), (60, {"y": -1300, "ease": E}), (680, {"y": 0})), out=T((0, {"y": 0, "ease": EIN}), (430, {"y": -1300}))),
        P("box", x, 196, W2, 500, radius=rad, border="8px solid #d9dfe8", shadow="inset 0 0 0 3px rgba(20,30,50,.6)", **dn(60)),
        P("box", x, 712, W2, 268, radius=rad2, background=f"linear-gradient(180deg, color-mix(in srgb, {alt} 92%, #fff), color-mix(in srgb, {alt} 74%, #000))", **dn(140)),
        P("box", x, 712, W2, 268, radius=rad2, border="8px solid #d9dfe8", **dn(140)),
        txt("{poll}{region}", x + 40, 726, W2 - 80, 110, 88, n(MONT8), side=s, upper=True, sub=50, subRaise=22, subGap=10, squeeze=.5, in_=T((0, {"opacity": 0, "y": 30}), (660, {"opacity": 0, "y": 30, "ease": E}), (940, {"opacity": 1, "y": 0})), out=gone(0, 140)),
        txt("{name}", x + 40, 832, W2 - 80, 48, 38, n(MONT6), side=s, color=f"{s}1Ink", spacing=14, upper=True, squeeze=.6, in_=fade(760, 220), out=gone(0, 140)),
        txt("({rec})", x + 40, 884, W2 - 80, 54, 42, n(MONT8), side=s, color=f"{s}1Ink", in_=fade(840, 220), out=gone(0, 140)),
    ]
rows += [img("cbs-plate", 960 - 310, 74, 620, 114, in_=T((0, {"y": -400}), (200, {"y": -400, "ease": E}), (760, {"y": 0})), out=T((0, {"y": 0, "ease": EIN}), (430, {"y": -1300}))),
         P("box", 300, 990, 1320, 78, background="linear-gradient(180deg,#eef1f4,#aeb6c1)", border="3px solid #8a94a3", in_=T((0, {"y": 300}), (420, {"y": 300, "ease": E}), (820, {"y": 0})), out=T((0, {"y": 0, "ease": EIN}), (300, {"y": 300}))),
         txt("{arena} - {city}, {state}", 330, 992, 1260, 74, 50, n(MONT8), color="#0d1a33", upper=True, squeeze=.5, in_=T((0, {"y": 300}), (420, {"y": 300, "ease": E}), (820, {"y": 0})), out=T((0, {"y": 0, "ease": EIN}), (300, {"y": 300})))]
CF = [MONT8, MONT6]
# Its bar in the building: a panel a side, their marks big in it, cut to a
# point, themselves again in outline beyond.
bar = []
for s, w in SD:
    x = 440 if s == "away" else 960
    edge = "polygon(0 0, 70% 0, 100% 50%, 70% 100%, 0 100%)" if s == "away" else "polygon(30% 0, 100% 0, 100% 100%, 30% 100%, 0 50%)"
    mx = x if s == "away" else x + 180
    o = dict(in_=T((0, {"x": w * 0, "opacity": 0, "scaleX": .02}), (60, {"opacity": 1, "scaleX": .02, "ease": E}), (520, {"opacity": 1, "scaleX": 1}), origin="100% 50%" if s == "away" else "0% 50%"), out=gone(0, 220))
    bar += [
        P("box", x, 0, 520, 300, background=f"linear-gradient(180deg, {s}0, color-mix(in srgb, {s}0 72%, #000))", **o),
        P("logo", x + (150 if s == "away" else -90), -70, 440, 440, side=s, ink="rgba(255,255,255,.28)", inkAs="edges", inkLine=.006, clip="inset(16% 0 16% 0)", in_=late(420, 900, {"x": -w * 60, "opacity": 0}), out=gone(0, 200)),
        P("box", mx, 0, 340, 300, clip=edge, background="linear-gradient(180deg,#eef1f5,#8a919c)", **o),
        P("box", mx + (0 if s == "away" else 7), 0, 333, 300, clip=edge, background=f"linear-gradient(180deg, {s}0, color-mix(in srgb, {s}0 82%, #000))", **o),
        P("logo", mx - 10 + (0 if s == "away" else 20), -30, 340, 340, side=s, clip="inset(9% 2% 9% 2%)", shadow="0 4px 8px rgba(0,0,0,.45)", in_=late(300, 700, {"scale": 1.5, "opacity": 0}), out=gone(0, 200)),
        P("box", x, 178, 520, 122, background="linear-gradient(180deg,rgba(10,12,18,.25),rgba(10,12,18,.72))", in_=fade(520, 200), out=gone(0, 200)),
        txt("{poll} {region}", x + 20, 182, 480, 44, 34, n(MONT6), side=s, upper=True, sub=26, squeeze=.55, shadow=SOFT, in_=fade(620, 220), out=gone(0, 160)),
        txt("{name}", x + 20, 226, 480, 60, 48, n(MONT8), side=s, upper=True, squeeze=.55, shadow=SOFT, in_=fade(680, 220), out=gone(0, 160)),
    ]
bar += [P("box", 440, 300, 1040, 60, background="linear-gradient(180deg,#3a3d44,#1b1d22)", in_=fade(500, 200), out=gone(0, 200)),
        txt("{arena} - {city}, {state}", 462, 300, 790, 60, 34, n(MONT6), align="left", upper=True, spacing=1, squeeze=.5, in_=fade(760, 220), out=gone(0, 160)),
        P("box", 1270, 300, 210, 60, clip="polygon(10% 0,100% 0,100% 100%,10% 100%,0 50%)", background="linear-gradient(180deg,#2467e0,#0b3fae)", in_=late(640, 940, {"x": 200, "opacity": 0}), out=gone(0, 200)),
        img("cbs-tag", 1300, 304, 162, 52, in_=fade(860, 220), out=gone(0, 160))]
bar = [p for p in bar]
save("college-cbs", {"open": {"hold": scene(rows, ms=3000, image=ARENA, background="#0a0c12", font=n(MONT8), fonts=CF), "over": "city"},
                     "matchup": {"width": W, "height": 460, "span": 1, "place": "center", "bottom": 0, "font": n(MONT8), "fonts": CF, "pieces": bar}})

# ---- Big Ten Network
RAG = {"away": "polygon(3% 0,97% 0,97% 16%,100% 16%,100% 33%,94% 33%,94% 50%,98% 50%,98% 66%,92% 66%,92% 83%,96% 83%,96% 100%,2% 100%,2% 83%,0 83%,0 66%,4% 66%,4% 50%,1% 50%,1% 33%,5% 33%,5% 16%,3% 16%)"}
RAG["home"] = "polygon(" + ",".join(f"{100 - float(a.split()[0].strip('%')):g}% {a.split()[1]}" for a in RAG["away"][8:-1].split(",")) + ")"
pk = [img("btn-floor", 0, 780, W, 300, bleeds=True, in_=T((0, {"opacity": 0, "scaleX": .3}), (120, {"opacity": 0, "scaleX": .3, "ease": E}), (700, {"opacity": 1, "scaleX": 1})), out=gone(0, 220), loop=drift(3400, {"x": -40}, {"x": 40}))]
for s, w in SD:
    x = 130 if s == "away" else 1140; PW = 650
    sw = -w * 24
    slide = lambda t, d=1: dict(in_=T((0, {"opacity": 0, "x": w * 900, "swing": sw * 3}), (t, {"opacity": 0, "x": w * 900, "swing": sw * 3, "ease": E}), (t + 60, {"opacity": 1}), (t + 640, {"x": 0, "swing": sw})), out=T((0, {"x": 0, "swing": sw, "opacity": 1, "ease": EIN}), (380, {"x": w * 1300, "swing": sw * 3})))
    pk += [
        P("box", x, 610, PW, 330, clip=RAG[s], background=f"linear-gradient(180deg, color-mix(in srgb, {s}0 92%, #fff), color-mix(in srgb, {s}0 80%, #000))", **slide(120)),
        P("logo", x + PW / 2 - 165, 612, 330, 330, side=s, shadow=EDGE + ", 0 8px 12px rgba(0,0,0,.4)", **slide(260)),
        img("btn-planks", x, 610, PW, 330, clip=RAG[s], opacity=.8, **slide(120)),
        P("box", x - (0), 536, PW, 74, background=f"color-mix(in srgb, {s}0 86%, #000)", border="4px solid #f4f6f8", **slide(200)),
        P("box", x + (0 if s == "away" else PW - 110), 536, 110, 74, background=f"color-mix(in srgb, {s}0 70%, #000)", border="4px solid #f4f6f8", **slide(200)),
        txt("{rec}", x + (0 if s == "away" else PW - 110), 536, 110, 74, 42, n(COND), side=s, squeeze=.6, **slide(200)),
        txt("{poll} {region} {name}", x + (122 if s == "away" else 12), 536, PW - 134, 74, 58, n(COND), side=s, upper=True, sub=42, squeeze=.4, pad=[14, 18], **slide(200)),
    ]
pk += [img("btn-plate", 960 - 205, 540, 410, 363, in_=T((0, {"opacity": 0, "scale": 2.4, "swing": 90}), (60, {"opacity": 0, "scale": 2.4, "swing": 90, "ease": E}), (180, {"opacity": 1}), (720, {"scale": 1, "swing": 0})), out=gone(0, 260, scale=1.8)),
       P("box", 620, 922, 680, 80, clip="polygon(2.4% 0,97.6% 0,100% 100%,0 100%)", background="#f4f6f8", in_=late(520, 860, {"y": 160, "opacity": 0}), out=gone(0, 200)),
       P("box", 628, 926, 664, 72, clip="polygon(2.4% 0,97.6% 0,100% 100%,0 100%)", background="linear-gradient(180deg,#2c5478,#122a41)", in_=late(520, 860, {"y": 160, "opacity": 0}), out=gone(0, 200)),
       txt("{arena} - {city}, {state}", 650, 926, 620, 72, 46, n(CONDI), italic=True, upper=True, squeeze=.45, in_=fade(860, 220), out=gone(0, 140))]
BF = [COND, CONDI]
save("college-big-ten-network", {"open": {"hold": scene(pk, ms=3000, image=ARENA, background="#0a0c12", font=n(COND), fonts=BF), "over": "city"}, "matchup": low(pk, 500, font=n(COND), fonts=BF)})

# ---- NBC
dr = []
for s, w in SD:
    cx = 470 if s == "away" else 1450; DW = 480
    x = cx - DW / 2
    fl = {"scaleX": -1} if s == "home" else {}
    hit = lambda t, o=1: dict(in_=T((0, {"opacity": 0, "y": 600, "turn": w * 40}), (t, {"opacity": 0, "y": 600, "turn": w * 40, "ease": "cubic-bezier(.2,1.25,.4,1)"}), (t + 40, {"opacity": 1}), (t + 560, {"y": 0, "turn": -w * 9})), out=T((0, {"y": 0, "turn": -w * 9, "opacity": 1, "ease": EIN}), (380, {"y": 700, "turn": w * 30})))
    flip = lambda h: {"in_": {"origin": "50% 50%", "moves": [{**m, "scaleX": -1} for m in h["in_"]["moves"]]}, "out": {"origin": "50% 50%", "moves": [{**m, "scaleX": -1} for m in h["out"]["moves"]]}} if s == "home" else h
    dr += [
        P("box", x + (DW * .45 if s == "away" else DW * .03), 560 + 20, DW * .52, DW - 40, background=f"{s}0", radius="0 60% 60% 0 / 0 50% 50% 0" if s == "away" else "60% 0 0 60% / 50% 0 0 50%", in_=T((0, {"opacity": 0, "y": 600}), (100, {"opacity": 0, "y": 600, "ease": "cubic-bezier(.2,1.25,.4,1)"}), (140, {"opacity": 1}), (660, {"opacity": 1, "y": 0})), out=T((0, {"y": 0, "opacity": 1, "ease": EIN}), (380, {"y": 700}))),
        img("nbc-shell", x, 560, DW, DW, **flip(hit(100))), img("nbc-drum", x, 560, DW, DW, **flip(hit(100))),
        P("logo", x + (DW * .45 if s == "away" else DW * .55) - 145, 560 + DW / 2 - 165, 290, 290, side=s, shadow="0 3px 3px rgba(0,0,0,.35)", **hit(180)),
        *[img("nbc-bolt", cx + a, b, z, z, in_=T((0, {"opacity": 0, "scale": .2}), (640 + d, {"opacity": 0, "scale": .2, "turn": r}), (660 + d, {"opacity": 1, "scale": .6, "turn": r, "ease": E}), (960 + d, {"opacity": 1, "scale": 1.1, "turn": r, "x": e, "y": f}), (1200 + d, {"opacity": 0, "scale": 1.2, "turn": r, "x": e * 1.6, "y": f * 1.6}))) for a, b, z, r, d, e, f in ((w * 250 - 60, 600, 110, 0, 0, w * 60, -50), (w * 290 - 40, 720, 90, 60, 60, w * 80, -10), (w * 170 - 40, 540, 70, -40, 90, w * 30, -70))],
        P("box", 0 if s == "away" else 1160, 960, 760, 58, clip="polygon(0 0,95% 0,100% 100%,0 100%)" if s == "away" else "polygon(5% 0,100% 0,100% 100%,0 100%)", background="linear-gradient(180deg,#2a2c31,#101114)", in_=late(300, 700, {"x": w * 800, "opacity": 1}, {"x": 0, "opacity": 1}), out=T((0, {"y": 0, "ease": EIN}), (300, {"y": 200}))),
        P("box", 700 if s == "away" else 1138, 960, 82, 58, clip="polygon(0 0,30% 0,100% 100%,70% 100%)" if s == "away" else "polygon(70% 0,100% 0,30% 100%,0 100%)", background="#ffc81f", in_=fade(660, 200), out=gone(0, 160)),
        txt("{poll}{region}", 60 if s == "away" else 1240, 960, 620, 58, 48, n(WIDE), side=s, align="center", upper=True, sub=30, subGap=10, squeeze=.5, in_=late(560, 860, {"x": w * 80, "opacity": 0}), out=gone(0, 140)),
        P("box", 0 if s == "away" else 960, 1018, 960, 62, background=f"linear-gradient({90 if s == 'away' else 270}deg, color-mix(in srgb, {s}0 62%, #000), #0b0c0e 72%)", in_=fade(420, 240), out=gone(0, 240)),
        txt("{rec} |  {crec}", 60 if s == "away" else 1240, 1018, 620, 62, 40, n(WIDE), side=s, sub=40, subFont=n(WIDEM), in_=fade(760, 220), out=gone(0, 140)),
    ]
dr += [txt("{home.conf}", 960 - 330, 588, 660, 116, 116, n(SAIR), color="#59b9f2", upper=True, squeeze=.6, shadow="0 0 0 transparent, 0 5px 0 #0b2b45, 0 10px 14px rgba(0,0,0,.6)", in_=late(260, 660, {"scale": 2.4, "opacity": 0}), out=gone(0, 220)),
       txt("BASKETBALL", 960 - 330, 692, 660, 150, 136, n(SAIR), color="#f3f5f7", squeeze=.5, shadow="0 5px 0 #51606d, 0 12px 14px rgba(0,0,0,.6)", in_=late(340, 740, {"scale": 2.4, "opacity": 0}), out=gone(0, 220)),
       img(RAW + "bugs/b9dbde8538e0f060.png", 960 - 85, 846, 170, 100, fit="contain", in_=late(520, 860, {"scale": .3, "opacity": 0}), out=gone(0, 200)),
       txt("{arena} |  {city}, {state}", 520, 1018, 880, 62, 34, n(WIDEM), upper=True, sub=34, squeeze=.45, in_=fade(860, 220), out=gone(0, 140))]
NF = [SAIR, WIDE, WIDEM]
# His strap, his figures on it.
strap = [
    P("box", 0, 26, 1560, 160, radius="0 0 26px 0", background="linear-gradient(180deg, away0, color-mix(in srgb, away0 62%, #000))", in_=T((0, {"scaleX": 0, "ease": E}), (460, {"scaleX": 1}), origin="0% 50%"), out=T((0, {"scaleX": 1, "ease": EIN}), (300, {"scaleX": 0}), origin="0% 50%")),
    P("box", 0, 26, 320, 160, clip="polygon(0 0,78% 0,100% 50%,78% 100%,0 100%)", background="linear-gradient(180deg, color-mix(in srgb, away1 88%, #fff), away1)", in_=late(80, 460, {"x": -340, "opacity": 1}, {"x": 0, "opacity": 1}), out=gone(0, 200)),
    P("logo", 60, 36, 140, 140, side="away", shadow="0 2px 5px rgba(0,0,0,.35)", in_=late(260, 580, {"scale": .4, "opacity": 0}), out=gone(0, 160)),
    txt("{number}", 330, 50, 70, 100, 44, n(WIDEM), side="away", slot=0, color="#fff", in_=fade(420, 200), out=gone(0, 140)),
    txt("{first}", 410, 38, 390, 48, 42, n(WIDE), align="left", side="away", slot=0, upper=True, squeeze=.5, in_=late(360, 640, {"x": -40, "opacity": 0}), out=gone(0, 140)),
    txt("{last}", 410, 84, 390, 54, 50, n(WIDE), align="left", side="away", slot=0, upper=True, squeeze=.5, in_=late(400, 680, {"x": -40, "opacity": 0}), out=gone(0, 140)),
    txt("{position}", 410, 138, 390, 38, 32, n(WIDEM), align="left", side="away", slot=0, in_=fade(560, 200), out=gone(0, 140)),
    P("box", 820, 0, 400, 40, clip="polygon(5% 0,96% 0,100% 100%,0 100%)", background="#141519", in_=late(520, 760, {"y": 40, "opacity": 0}), out=gone(0, 160)),
    txt("{label}", 840, 0, 360, 40, 28, n(WIDE), side="away", slot=0, upper=True, in_=fade(660, 200), out=gone(0, 140)),
    P("box", 814, 34, 730, 128, radius=8, background="rgba(6,14,10,.55)", border="2px solid color-mix(in srgb, away0 60%, #fff)", in_=fade(480, 240), out=gone(0, 180)),
]
for k in range(4):
    x = 822 + k * 179
    strap += [txt(f"{{stat{k}}}", x, 40, 176, 40, 28, n(WIDEM), side="away", slot=0, upper=True, squeeze=.45, in_=fade(600 + k * 60, 200), out=gone(0, 140)),
              txt(f"{{val{k}}}", x, 78, 176, 78, 64, n(WIDE), side="away", slot=0, squeeze=.5, in_=late(620 + k * 60, 880 + k * 60, {"y": 30, "opacity": 0}), out=gone(0, 140))]
save("college-nbc", {"open": {"hold": scene(dr, ms=3000, image=ARENA, background="#05070a", font=n(WIDE), fonts=NF), "over": "city"}, "matchup": low(dr, 520, font=n(WIDE), fonts=NF),
                     "name": {"width": 1560, "height": 200, "span": .8, "place": "center", "bottom": .05, "font": n(WIDE), "fonts": NF, "pieces": strap}})

# ---- TNT Sports
ZF = [WIDE, WIDEM]
tnt_title = scene([
    img("tnt-arena", -60, -34, 2040, 1148, bleeds=True, in_=T((0, {"scale": 1.3, "ease": "linear"}), (3200, {"scale": 1.02}))),
    img("tnt-sports", 960 - 320, 210, 640, 170, bleeds=True, in_=late(300, 800, {"y": -90, "scale": 1.5, "opacity": 0})),
    img("tnt-pregame", 960 - 520, 400, 1040, 255, bleeds=True, in_=T((0, {"opacity": 0, "scaleX": .2, "scale": 1.6}), (160, {"opacity": 0, "scaleX": .2, "scale": 1.6, "ease": E}), (260, {"opacity": 1}), (820, {"scaleX": 1, "scale": 1, "ease": "linear"}), (3200, {"scale": 1.06}))),
    P("box", -500, -300, 420, 1700, background="linear-gradient(90deg, rgba(255,255,255,0), rgba(255,255,255,.65), rgba(255,255,255,0))", bleeds=True, in_=T((0, {"opacity": 0, "turn": 16}), (1000, {"opacity": 0, "turn": 16}), (1001, {"opacity": 1, "x": 0, "turn": 16, "ease": "ease-in-out"}), (1600, {"x": 2500, "turn": 16}))),
], ms=2700, background="#1b1418", font=n(WIDE), fonts=ZF)
th = halves("tnt-arena")
RIMS = "linear-gradient(180deg,#fff,#8d9097 30%,#efeff1 55%,#6b6e75)"
for s, w in SD:
    cx = 960 + w * 470
    b = lambda t: dict(in_=late(t, t + 520, {"scale": 1.7, "x": w * 700, "opacity": 0}), out=T((0, {"x": 0, "ease": EIN}), (400, {"x": w * 1400})))
    th += [P("box", cx - 230, 170, 460, 460, radius=999, background=RIMS, shadow="0 20px 40px rgba(0,0,0,.45)", **b(60)), P("box", cx - 212, 188, 424, 424, radius=999, background="#2a2b30", **b(60)), P("box", cx - 204, 196, 408, 408, radius=999, background=f"linear-gradient(160deg, {s}0, color-mix(in srgb, {s}0 62%, #000))", **b(60)),
           P("logo", cx - 145, 255, 290, 290, side=s, shadow="0 5px 8px rgba(0,0,0,.4)", **b(140)),
           P("box", cx - 380, 690, 760, 130, radius=999, background=RIMS, shadow="0 14px 30px rgba(0,0,0,.4)", **b(200)), P("box", cx - 370, 700, 740, 110, radius=999, background="#2a2b30", **b(200)), P("box", cx - 365, 705, 730, 100, radius=999, background="linear-gradient(180deg,#f3f3f4,#cfd0d4 60%,#a9abb1)", **b(200)),
           txt("{poll} {region}", cx - 330, 705, 660, 100, 62, n(WIDE), side=s, color="#17181c", upper=True, sub=36, squeeze=.45, **b(240)),
           txt("{name}  |{rec}", cx - 340, 838, 680, 50, 36, n(WIDE), side=s, upper=True, sub=36, subFont=n(WIDEM), squeeze=.5, shadow=SOFT, in_=fade(860, 220), out=gone(0, 140))]
th += [img("tnt-sports", 960 - 200, 350, 400, 106, in_=T((0, {"opacity": 0, "scale": 1.6}), (300, {"opacity": 0, "scale": 1.6, "ease": E}), (760, {"opacity": 1, "scale": 1})), out=gone(0, 220)),
       txt("{arena}  |{city}, {state}", 460, 960, 1000, 50, 34, n(WIDE), upper=True, sub=34, subFont=n(WIDEM), squeeze=.5, shadow=SOFT, in_=fade(960, 220), out=gone(0, 140))]
save("college-tnt", {"open": {"title": tnt_title, "hold": scene(th, ms=3000, font=n(WIDE), fonts=ZF)}})

# ---- March Madness: over the host city, as it is
MF = [COND, CONDL]
mm = [img("mm-floor", 0, 830, W, 250, bleeds=True, in_=T((0, {"y": 320}), (40, {"y": 320, "ease": E}), (520, {"y": 0})), out=T((0, {"y": 0, "ease": EIN}), (320, {"y": 330})))]
for s, w in SD:
    x = -60 if s == "away" else 1180; clip = "polygon(0 0,100% 34%,100% 100%,0 100%)" if s == "away" else "polygon(0 34%,100% 0,100% 100%,0 100%)"
    wall = dict(in_=T((0, {"x": w * 900}), (80, {"x": w * 900, "ease": E}), (600, {"x": 0})), out=T((0, {"x": 0, "ease": EIN}), (360, {"x": w * 1000})))
    mm += [P("box", x, 640, 800, 250, clip=clip, background="#0f1318", **wall), P("box", x, 652, 800, 230, clip=clip, background=f"{s}0", **wall), img("mm-crowd", x, 652, 800, 230, fit="cover", clip=clip, **wall)]
for s, w in SD:
    mm.append(P("logo", (330 if s == "away" else 1590) - 170, 590, 340, 280, side=s, shadow=EDGE + ", 0 10px 14px rgba(0,0,0,.45)", in_=T((0, {"opacity": 0, "y": -500, "scale": 1.5}), (320, {"opacity": 0, "y": -500, "scale": 1.5, "ease": "cubic-bezier(.3,1.2,.5,1)"}), (380, {"opacity": 1}), (760, {"y": 0, "scale": 1})), out=T((0, {"y": 0, "opacity": 1, "ease": EIN}), (300, {"y": 500}))))
mm.append(P("box", 490, 684, 940, 278, radius=20, background="rgba(233,240,243,.88)", shadow="0 10px 24px rgba(0,0,0,.25)", in_=T((0, {"opacity": 0, "y": 200, "scaleY": .6}), (240, {"opacity": 0, "y": 200, "scaleY": .6, "ease": E}), (640, {"opacity": 1, "y": 0, "scaleY": 1})), out=gone(0, 240)))
I = lambda t: dict(in_=late(t, t + 280, {"y": 26, "opacity": 0}), out=gone(0, 140))
mm += [txt("{title}  |{city}, {state}", 520, 698, 880, 62, 48, n(COND), color="#23272c", upper=True, sub=46, subFont=n(CONDL), squeeze=.55, **I(560)), P("box", 600, 768, 720, 5, background="#23272c", in_=T((0, {"scaleX": 0}), (560, {"scaleX": 0, "ease": E}), (900, {"scaleX": 1})), out=gone(0, 140)),
       txt("vs", 915, 806, 90, 70, 58, n(COND), color="#23272c", upper=True, **I(760))]
for s, w in SD:
    x = 510 if s == "away" else 1006
    mm += [txt("{poll}{region}", x, 786, 404, 86, 78, n(COND), side=s, color=f"color-mix(in srgb, {s}0 88%, #000)", upper=True, sub=36, subRaise=22, subGap=6, squeeze=.45, together="mm", **I(660)), txt("{name}", x, 868, 404, 64, 52, n(CONDL), side=s, color=f"color-mix(in srgb, {s}0 88%, #000)", upper=True, squeeze=.5, together="mn", **I(720))]
star = scene([
    img("mm-star", 0, 0, W, H, bleeds=True, in_=T((0, {"scale": 1.12, "ease": "linear"}), (7000, {"scale": 1}))),
    P("box", -400, -300, 1700, 1300, clip="polygon(0 0,82% 0,62% 34%,0 84%)", background="away0", bleeds=True, in_=T((0, {"x": -1300, "y": -300, "ease": E}), (520, {"x": 0, "y": 0}))),
    img("mm-crowd", -400, -300, 1700, 1300, fit="cover", clip="polygon(0 0,82% 0,62% 34%,0 84%)", bleeds=True, in_=T((0, {"x": -1300, "y": -300, "ease": E}), (520, {"x": 0, "y": 0}))),
    *[P("box", bx, by, l, 9, background="away0", in_=T((0, {"scaleX": 0, "turn": an}), (300 + i * 80, {"scaleX": 0, "turn": an, "ease": E}), (720 + i * 80, {"scaleX": 1, "turn": an}), origin="0% 50%")) for i, (bx, by, l, an) in enumerate(((1000, 100, 420, 50), (380, 1050, 480, -40)))],
    P("portrait", 60, 120, 860, 960, side="away", slot=0, bleeds=True, shadow="0 0 30px rgba(0,0,0,.45)", in_=late(300, 800, {"x": -260, "opacity": 0})),
    P("logo", 1320, 210, 150, 150, side="away", in_=late(420, 740, {"scale": .4, "opacity": 0})),
    txt("{number}", 1540, 210, 150, 150, 112, n(COND), side="away", slot=0, color="awayInk", background="away0", radius=14, border="8px solid #fff", shadow="0 6px 14px rgba(0,0,0,.35)", in_=late(480, 800, {"scale": .4, "opacity": 0})),
    txt("{first}", 940, 380, 750, 170, 176, n(COND), align="right", side="away", slot=0, color="away0", upper=True, squeeze=.45, shadow="0 0 0 #fff, 3px 5px 0 #fff, 6px 12px 12px rgba(0,0,0,.25)", in_=late(540, 880, {"x": 300, "opacity": 0})),
    txt("{last}", 840, 540, 850, 220, 236, n(COND), align="right", side="away", slot=0, color="away0", upper=True, squeeze=.4, shadow="0 0 0 #fff, 3px 5px 0 #fff, 6px 12px 12px rgba(0,0,0,.25)", in_=late(600, 940, {"x": 300, "opacity": 0})),
    txt("{region} {name}", 940, 764, 750, 76, 66, n(CONDI), align="right", side="away", slot=0, italic=True, color="away0", upper=True, squeeze=.45, in_=late(680, 1000, {"x": 200, "opacity": 0})),
    *[x for k in range(4) for x in (txt(f"{{val{k}}}", 890 + k * 205, 870, 200, 84, 78, n(COND), side="away", slot=0, color="#1c1f24", squeeze=.5, in_=late(860 + k * 60, 1120 + k * 60, {"y": 30, "opacity": 0})), txt(f"{{stat{k}}}", 890 + k * 205, 948, 200, 40, 32, n(CONDL), side="away", slot=0, color="#3b4047", upper=True, squeeze=.5, in_=fade(940 + k * 60, 220)))],
], font=n(COND), fonts=MF + [CONDI], background="#e9e9e8")
save("college-march-madness", {"open": {"hold": scene(mm, ms=3200, image=ARENA, background="#0a0c12", font=n(COND), fonts=MF), "over": "city"}, "matchup": low(mm, 560, font=n(COND), fonts=MF), "star": star})
