# ESPN'S NBA OPENING, and ABC's Saturday night and Christmas: off Alex's
# recording of the Wizards at the Celtics (project files espn.webm, sheets
# espnopen.jpg, espnopen2.jpg) and a still of the Lakers at the Timberwolves'
# (threads/broadcast-opens, Z1EKIovsg6o). Down a tunnel of steel rings with
# the league's man on every face of it, all crimson; a ring of light; the
# night's sign lit white in a black set, red smoke on either side, a steel
# ball rolling across. Then the two teams: a wall of each one's color, their
# marks standing in front, the round NBA on ESPN emblem between them.
# Its wipe is the team's color with its mark in lines, up through the
# picture; a star's card his name three times over behind him, his figures in
# a table.
from olib import *

F = [woff("ES Tall", "League Gothic:wdth@75"), woff("ES Mono", "JetBrains Mono:wght@700"), woff("ES Arch", "Archivo:wdth,wght@112,800")]
T = mv


def title(sign, w=900, h=620):
    a, b = 1150, 1430
    return scene([
        img("esn-tunnel", -160, -90, 2240, 1260, bleeds=True, in_=T((0, {"opacity": 0, "scale": 2.4, "turn": -40}), (90, {"opacity": 1, "scale": 2.0, "turn": -34, "ease": "cubic-bezier(.1,.7,.5,1)"}), (560, {"scale": 1.0, "turn": 6, "ease": "ease-in"}), (a, {"opacity": 1, "scale": 3.4, "turn": 34}), (a + 90, {"opacity": 0, "scale": 4.2}))),
        P("box", -400, -300, 2720, 1680, background="radial-gradient(50% 50% at 50% 50%, rgba(255,20,80,.75), rgba(255,10,60,0) 70%)", bleeds=True, in_=T((0, {"opacity": 0}), (820, {"opacity": 0, "ease": "ease-in"}), (a, {"opacity": 1}), (a + 160, {"opacity": 0}))),
        img("esn-set", 0, 0, W, H, bleeds=True, in_=T((0, {"opacity": 0, "scale": 1.16}), (a - 60, {"opacity": 0, "scale": 1.16}), (a + 260, {"opacity": 1, "ease": "ease-out"}), (4200, {"scale": 1.0}))),
        P("box", 960 - 300, 140, 600, 600, radius=999, border="16px solid #ff2a60", shadow="0 0 40px rgba(255,30,90,.9)", bleeds=True, in_=T((0, {"opacity": 0, "scale": .35}), (a - 30, {"opacity": 0, "scale": .35, "ease": "ease-out"}), (a + 40, {"opacity": 1, "scale": .7, "ease": "ease-in"}), (b, {"opacity": 1, "scale": 2.6}), (b + 60, {"opacity": 0, "scale": 3}))),
        img(sign, 960 - w * .59, 130, w * 1.18, h * 1.18, bleeds=True, in_=T((0, {"opacity": 0, "scale": 1.5, "swing": 34, "turn": -5}), (b - 90, {"opacity": 0, "scale": 1.5, "swing": 34, "turn": -5, "ease": "linear"}), (b - 40, {"opacity": .5}), (b, {"opacity": .15, "scale": 1.3}), (b + 50, {"opacity": 1, "scale": 1.2, "swing": 16, "ease": E}), (b + 380, {"scale": 1.0, "swing": 9, "turn": -3, "ease": "linear"}), (4200, {"scale": .955, "swing": 5, "turn": -2.4}))),
        img("esn-ball", 1450, 640, 300, 300, bleeds=True, in_=T((0, {"opacity": 0, "x": 700, "turn": 0}), (1700, {"opacity": 0, "x": 700}), (1701, {"opacity": 1, "x": 640, "y": 30, "scale": 1.2, "turn": 0, "ease": "linear"}), (4300, {"x": -330, "y": -10, "scale": .55, "turn": -560}))),
    ], ms=3300, background="#000", font="ES Tall", fonts=F)


def hold(emblem):
    ps = [
        P("box", -400, -200, 1360, 1480, background="linear-gradient(90deg, away0, color-mix(in srgb, away0 88%, #000))", bleeds=True, in_=T((0, {"x": -1500, "ease": E}), (420, {"x": 0})), out=T((0, {"x": 0, "ease": EIN}), (430, {"x": -1500}))),
        P("box", 960, -200, 1360, 1480, background="linear-gradient(270deg, home0, color-mix(in srgb, home0 88%, #000))", bleeds=True, in_=T((0, {"x": 1500, "ease": E}), (420, {"x": 0})), out=T((0, {"x": 0, "ease": EIN}), (430, {"x": 1500}))),
        *[img("esn-room", 0, 0, W, H, bleeds=True, clip=c, in_=T((0, {"x": d, "ease": E}), (420, {"x": 0})), out=T((0, {"x": 0, "ease": EIN}), (430, {"x": d}))) for c, d in (("inset(0 49.95% 0 0)", -1500), ("inset(0 0 0 49.95%)", 1500))],
    ]
    for s, cx, way in (("away", 470, -1), ("home", 1450, 1)):
        big = lambda k: dict(in_=T((0, {"opacity": 0, "x": way * 1100, "scale": 1.9, "swing": -way * 50}), (180, {"opacity": 0, "x": way * 1100, "scale": 1.9, "swing": -way * 50}), (190, {"opacity": 1, "ease": E}), (820, {"x": 0, "scale": 1, "swing": -way * 16})), out=T((0, {"x": 0, "scale": 1, "opacity": 1, "swing": -way * 16, "ease": EIN}), (400, {"x": way * 1200, "scale": 1.6, "swing": -way * 40})))
        # (its thickness: itself again behind it, dark)
        ps.append(P("logo", cx - 290 - way * 12, 208, 580, 560, side=s, ink="#0c0d0f", shadow="0 26px 26px rgba(0,0,0,.55)", bleeds=True, **big(0)))
        ps.append(P("logo", cx - 290 - way * 5, 203, 580, 560, side=s, ink="#d9dcdd", bleeds=True, **big(0)))
        ps.append(P("logo", cx - 290, 200, 580, 560, side=s, bleeds=True, loop=drift(5200, {"y": 0}, {"y": -5}), **big(0)))
        ps.append(txt("{region}", cx - 320, 794, 640, 40, 30, "ES Mono", side=s, color=f"{s}Ink", spacing=3, upper=True, bleeds=True, in_=late(700, 980, {"y": 26, "opacity": 0}, {"y": 0, "opacity": .92}), out=gone(0, 160)))
        ps.append(txt("{name}", cx - 320, 830, 640, 110, 118, "ES Tall", side=s, color=f"{s}Ink", upper=True, squeeze=.7, bleeds=True, in_=late(760, 1060, {"y": 40, "opacity": 0}), out=gone(0, 160)))
    ps.append(img(emblem, 960 - 190, 300, 380, 380, in_=T((0, {"opacity": 0, "scale": .3, "swing": 180}), (260, {"opacity": 0, "scale": .3, "swing": 180, "ease": E}), (420, {"opacity": 1}), (1000, {"scale": 1, "swing": 0})), out=T((0, {"opacity": 1, "scale": 1, "ease": EIN}), (300, {"opacity": 0, "scale": 3}))))
    ps.append(txt("{arena} |- {city}, {state}", 560, 1008, 800, 44, 28, "ES Arch", color="#e9ecec", upper=True, shadow="0 2px 8px #000", in_=fade(980, 260), out=gone(0, 160)))
    return scene(ps, ms=3000, font="ES Tall", fonts=F)


# The wipe: the team's color up through the picture, its mark in lines on it.
wipe = scene([
    P("box", -400, -200, 2720, 1480, background="away0", bleeds=True, in_=T((0, {"y": 1500, "ease": "cubic-bezier(.2,.7,.3,1)"}), (340, {"y": 0}), (740, {"y": 0, "ease": "cubic-bezier(.7,0,.8,.3)"}), (1090, {"y": -1500}))),
    P("logo", 460, 40, 1000, 1000, side="away", ink="away3", inkAs="lines", inkLine=.02, bleeds=True, in_=T((0, {"y": 1650, "scale": 1.5, "ease": "cubic-bezier(.2,.7,.3,1)"}), (400, {"y": 0, "scale": 1.42, "ease": "linear"}), (740, {"y": -40, "scale": 1.38, "ease": "cubic-bezier(.7,0,.8,.3)"}), (1090, {"y": -1560}))),
], font="ES Tall")

# A star's card.
rows = []
for k in range(4):
    y = 405 + k * 128; t = 620 + k * 90
    rows += [txt(f"{{stat{k}}}", 800, y, 360, 90, 50, "ES Arch", align="left", side="away", slot=0, squeeze=.6, in_=late(t, t + 300, {"x": 60, "opacity": 0})),
             txt(f"{{val{k}}}", 1150, y, 330, 90, 76, "ES Mono", align="center", side="away", slot=0, squeeze=.5, in_=late(t + 40, t + 340, {"x": 60, "opacity": 0})),
             txt(f"{{note{k}}}", 1470, y, 330, 90, 46, "ES Mono", align="right", side="away", slot=0, color="#c9cdcf", squeeze=.6, in_=late(t + 80, t + 380, {"x": 60, "opacity": 0}))]
star = scene([
    P("box", -400, -200, 2720, 1480, background="linear-gradient(110deg, color-mix(in srgb, away0 34%, #050607), #060708 40%, #060708 74%, color-mix(in srgb, away0 26%, #060708))", bleeds=True),
    *[txt("{last}", 70, 110 + k * 292, 660, 292, 330, "ES Tall", align="center", side="away", slot=0, color=f"color-mix(in srgb, away0 {c}%, #060708)", upper=True, squeeze=.35, in_=late(430 + k * 80, 860 + k * 80, {"x": -500, "opacity": 0})) for k, c in enumerate((100, 72, 46))],
    P("portrait", 90, 90, 620, 990, side="away", slot=0, shadow="0 0 30px rgba(0,0,0,.7)", in_=late(420, 900, {"x": -120, "opacity": 0})),
    P("box", 776, 118, 1064, 132, background="away0", in_=T((0, {"scaleX": 0}), (440, {"scaleX": 0, "ease": E}), (760, {"scaleX": 1}), origin="0% 50%")),
    txt("{first} {last}", 806, 128, 800, 72, 58, "ES Mono", align="left", side="away", slot=0, color="awayInk", upper=True, squeeze=.6, in_=late(600, 880, {"x": 50, "opacity": 0})),
    txt("{label}", 806, 200, 420, 40, 24, "ES Mono", align="left", side="away", slot=0, color="#fff", background="#0a0b0c", upper=True, radius=20, hug=[14, 14], in_=fade(780, 200)),
    P("logo", 1704, 126, 116, 116, side="away", ink="away3", inkAs="lines", inkLine=.022, in_=fade(700, 260)),
    *rows,
], font="ES Tall", fonts=F, background="#060708")

# His name, low on the left as he warms up.
# (A white tab over what he has done lately, a red line under for the one
# thing more: as on Christmas Day 2026.)
ME = {"side": "away", "slot": 0}
name = {"width": 1100, "height": 178, "span": .56, "place": "left", "bottom": .05, "font": "ES Arch", "fonts": F, "pieces": [
    P("box", 516, 0, 440, 36, background="#ffffff", needs="{lately}", in_=late(420, 640, {"scaleY": 0}) | {"origin": "50% 100%"}, out=gone(0, 200), **ME),
    txt("{lately}", 532, 0, 408, 36, 25, "ES Arch", align="left", color="#111214", upper=True, squeeze=.6, in_=fade(560, 180), out=gone(0, 160), **ME),
    P("box", 0, 36, 420, 100, background="away0", in_=T((0, {"scaleX": 0, "ease": E}), (260, {"scaleX": 1}), origin="0% 50%"), out=gone(0, 220)),
    txt("{first}", 26, 46, 300, 30, 27, "ES Arch", align="left", color="awayInk", upper=True, squeeze=.7, in_=fade(200, 160), out=gone(0, 160), **ME),
    txt("{last}", 26, 76, 300, 52, 47, "ES Arch", align="left", color="awayInk", upper=True, squeeze=.55, in_=fade(240, 160), out=gone(0, 160), **ME),
    txt("{number}", 322, 36, 88, 100, 36, "ES Mono", color="awayInk", in_=fade(280, 160), out=gone(0, 160), **ME),
    P("box", 420, 36, 96, 100, background="away0", in_=fade(240, 120), out=gone(0, 220)),
    P("logo", 424, 42, 88, 88, side="away", ink="away3", inkAs="lines", inkLine=.022, in_=fade(280, 160), out=gone(0, 160)),
    P("box", 516, 36, 584, 100, background="#eceeef", in_=T((0, {"scaleX": 0}), (260, {"scaleX": 0, "ease": E}), (540, {"scaleX": 1}), origin="0% 50%"), out=gone(0, 220)),
    *[p for i in range(4) for p in (txt("{fig%d}" % i, 522 + i * 143, 42, 143, 58, 48, "ES Arch", color="#111214", squeeze=.5, in_=fade(480 + i * 60, 200), out=gone(0, 160), **ME), txt("{of%d}" % i, 522 + i * 143, 98, 143, 30, 25, "ES Arch", color="#4c5056", upper=True, in_=fade(480 + i * 60, 200), out=gone(0, 160), **ME))],
    P("box", 0, 136, 1100, 42, background="#d50a0a", needs="{more}", in_=late(600, 860, {"scaleX": 0}) | {"origin": "0% 50%"}, out=gone(0, 200), **ME),
    txt("{more}", 26, 136, 1048, 42, 30, "ES Arch", align="left", color="#ffffff", upper=True, squeeze=.6, in_=fade(800, 200), out=gone(0, 160), **ME),
]}

# (In the playoffs neither COURTSIDE nor SATURDAY PRIMETIME: the round emblem
# in the sign's place.)
for id, sign, emblem in (("nba-espn", "esn-court", "esn-emblem"), ("nba-abc", "esn-sat", "esn-emblem-abc"), ("nba-christmas", "esn-xmas", "esn-emblem"), ("nba-espn-playoffs", "esn-emblem", "esn-emblem"), ("nba-abc-playoffs", "esn-emblem-abc", "esn-emblem-abc")):
    save(id, {"open": {"title": title(sign, *((640, 640) if sign == emblem else ())), "hold": hold(emblem)}, "wipe": wipe, "star": star, "name": name})
