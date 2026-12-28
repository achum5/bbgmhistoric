# NBC'S NBA OPENING, Tuesday's, Sunday's and opening night's, and Peacock's
# Monday's: off Alex's recording of the Spurs at the Cavaliers (project files
# nbc.webm, sheet nbcopen.jpg) and stills of the other two nights'. Bands of
# colored light, down a tunnel of lamps, the league's man drawn in them, then
# the league's mark lit over "NBC | peacock"; and over the home town at night,
# held still, the two teams' marks in lines of white light, their names under
# them in heavy condensed capitals - then the night's own title. Sunday's title
# is its own set, blue beams on a dark floor.
from olib import *

T = lambda *ms, **k: mv(*ms, **k)


def title(kind):
    P0 = [
        img("nbc-bands", -160, -90, 2240, 1260, fit="cover", bleeds=True, in_=T((0, {"opacity": 0, "x": -180, "y": -110, "scale": 1.25}), (140, {"opacity": 1}), (520, {"opacity": 1, "x": 150, "y": 90, "scale": 1.3}), (640, {"opacity": 0, "scale": 1.6}))),
        img("nbc-tunnel", 0, 0, W, H, fit="cover", bleeds=True, in_=T((0, {"opacity": 0, "scale": 1}), (430, {"opacity": 0, "scale": 1}), (560, {"opacity": 1, "scale": 1.15, "ease": "ease-in"}), (1050, {"opacity": 1, "scale": 2.2}), (1200, {"opacity": 0, "scale": 3.2}))),
        img("nbc-set", 0, 0, W, H, fit="cover", bleeds=True, in_=T((0, {"opacity": 0, "scale": 1.0}), (980, {"opacity": 0}), (1180, {"opacity": 1}), (3400, {"scale": 1.14}))),
        img("nbc-lamps", 960 - 490, 430 - 602, 980, 1204, in_=T((0, {"opacity": 0, "scale": 1.5}), (900, {"opacity": 0, "scale": 1.5, "ease": E}), (1080, {"opacity": 1, "scale": 1.2, "ease": E}), (1350, {"opacity": .9, "scale": .62}), (1560, {"opacity": 0, "scale": .56}))),
    ]
    sunday = kind == "sunday"
    end = 2350 if sunday else 2700
    P0 += [
        img("nbc-nba", 960 - 118, 180, 236, 537, in_=T((0, {"opacity": 0, "scale": 1.12}), (1300, {"opacity": 0, "scale": 1.12, "ease": E}), (1520, {"opacity": 1, "scale": 1, "ease": "linear"}), (end - 1, {"opacity": 1, "scale": .93}), (end, {"opacity": 0 if sunday else 1, "scale": .93}))),
        img("nbc-lockup", 960 - 345, 780, 690, 100, in_=T((0, {"opacity": 0, "scaleX": .4, "scaleY": 1}), (1420, {"opacity": 0, "scaleX": .4, "ease": E}), (1720, {"opacity": 1, "scaleX": 1}), (end - 1, {"opacity": 1}), (end, {"opacity": 0 if sunday else 1}))),
    ]
    if sunday:
        P0 += [
            img("nbc-sunday", 0, 0, W, H, fit="cover", bleeds=True, in_=T((0, {"opacity": 0, "scale": 1.3}), (end - 1, {"opacity": 0, "scale": 1.3}), (end, {"opacity": 1, "scale": 1.3, "ease": E}), (end + 900, {"scale": 1.05, "ease": "linear"}), (end + 2200, {"scale": 1}))),
            img("nbc-snb", 960 - 620, 220, 1240, 640, in_=late(end + 60, end + 520, {"scale": 2.3, "opacity": 0})),
        ]
    # (white light over the cut to what is next)
    ms = 4300 if sunday else 2750
    P0.append(P("box", -400, -300, 2720, 1680, background="radial-gradient(45% 60% at 50% 45%, rgba(255,235,255,.95), rgba(200,90,220,.55) 45%, rgba(60,20,120,0) 80%)", bleeds=True, in_=T((0, {"opacity": 0}), (ms - 190, {"opacity": 0, "ease": "ease-in"}), (ms, {"opacity": 1}))))
    # (gone under the white)
    return scene(P0, ms=ms, background="#060208", font="LG", out=gone(0, 90))


def hold(kind):
    show = {"tuesday": ("nbc-coast", 900, 640, 190), "monday": ("nbc-monday", 1000, 420, 280)}.get(kind)
    END = 2300
    away_ = lambda **k: [(END, {**k}), (END + 260, {"opacity": 0})] if show else []
    OFF = T((0, {"opacity": 0}), (1, {"opacity": 0}))
    ends = lambda ms: OFF if show else gone(0, ms)
    ps = [
        P("box", -400, -300, 2720, 1680, background="linear-gradient(180deg, rgba(4,6,16,.5), rgba(4,6,16,.28) 45%, rgba(4,6,16,.62))", bleeds=True, out=gone(0, 420)),
        P("box", -400, -300, 2720, 1680, background="radial-gradient(45% 60% at 50% 45%, rgba(255,235,255,.95), rgba(200,90,220,.55) 45%, rgba(60,20,120,0) 80%)", bleeds=True, in_=T((0, {"opacity": 1, "scale": 1, "ease": "ease-out"}), (420, {"opacity": 0, "scale": 1.5})), out=T((0, {"opacity": 0}), (1, {"opacity": 0}))),
    ]
    G = "0 0 3px rgba(255,255,255,.95), 0 0 16px rgba(190,215,255,.75)"
    for s, cx, way in (("away", 520, -1), ("home", 1400, 1)):
        for k, (o, ln, dx, sh) in enumerate(((.35, .016, 14, None), (1, .0085, 0, G))):
            ps.append(P("logo", cx - 260 + dx * way, 190 - dx * .4, 520, 440, side=s, ink="#eaf2ff" if k else "#9fb4d6", inkAs="edges", inkLine=ln, shadow=sh, in_=T((0, {"opacity": 0, "x": way * 900, "scale": 2.6, "swing": -way * 30}), (90, {"opacity": 0, "x": way * 900, "scale": 2.6, "swing": -way * 30, "ease": E}), (260, {"opacity": o}), (800, {"opacity": o, "x": 0, "scale": 1, "swing": way * 9, "ease": "linear"}), (END, {"opacity": o, "scale": .97, "swing": way * 3}), *([(END + 260, {"opacity": 0, "scale": .9})] if show else [])), out=ends(260)))
        ps.append(txt("{region}", cx - 330, 676, 660, 34, 27, "Mont", side=s, spacing=12, upper=True, in_=T((0, {"opacity": 0}), (700, {"opacity": 0}), (900, {"opacity": .95}), *away_(opacity=.95)), out=ends(220)))
        ps.append(txt("{name}", cx - 330, 712, 660, 150, 158, "LG", side=s, upper=True, squeeze=.7, color="#ffffff" if s == "away" else "#f3d98a", shadow="0 4px 18px rgba(0,0,0,.6)", in_=T((0, {"opacity": 0, "y": 0, "scale": 2.4, "x": way * 380}), (420, {"opacity": 0, "scale": 2.4, "x": way * 380, "ease": E}), (520, {"opacity": 1}), (880, {"opacity": 1, "scale": 1, "x": 0}), *away_(opacity=1)), out=ends(220)))
    ps.append(img(RAW + "leagues/nba.png", 960 - 42, 330, 84, 191, in_=T((0, {"opacity": 0, "scale": .6}), (620, {"opacity": 0, "scale": .6, "ease": E}), (900, {"opacity": 1, "scale": 1}), *away_(opacity=1, scale=1)), out=ends(220)))
    if show:
        n, w, h, y = show
        ps.append(P("box", 960 - 900, -40, 1800, 1160, background="radial-gradient(50% 50% at 50% 50%, rgba(190,40,200,.75), rgba(90,30,190,.35) 45%, rgba(40,10,120,0) 75%)", in_=T((0, {"opacity": 0, "scale": .3}), (END + 60, {"opacity": 0, "scale": .3, "ease": E}), (END + 300, {"opacity": 1, "scale": 1}), (END + 900, {"opacity": 0, "scale": 1.3})), out=T((0, {"opacity": 0}), (1, {"opacity": 0}))))
        ps.append(img(n, 960 - w / 2, y, w, h, in_=late(END + 120, END + 480, {"scale": 1.35, "opacity": 0}), out=gone(0, 300, scale=1.12)))
    return scene(ps, ms=4300 if show else 3000, image=u("nbc-night.webp"), background="#05060c", font="LG", fonts=[woff("LG", "League Gothic:wdth@88"), woff("Mont", "Montserrat:wght@700")], out=gone(180, 420))


# A man warming up: a slab of dark glass, its corners round, his team's color
# lit at one end - what their bar over the building is made of.
ME = {"side": "away", "slot": 0}
LGF, MOF = woff("LG", "League Gothic:wdth@88"), woff("Mont", "Montserrat:wght@700")
name = {"width": 1120, "height": 206, "span": .56, "place": "left", "bottom": .06, "font": "LG", "fonts": [LGF, MOF], "pieces": [
    P("box", 0, 0, 1120, 206, background="linear-gradient(180deg, rgba(52,56,74,.94), rgba(14,16,28,.96) 48%, rgba(6,7,14,.97) 50%, rgba(24,26,42,.96))", radius=22, border="2px solid rgba(255,255,255,.38)", in_=late(0, 420, {"scaleX": 0, "opacity": 0}) | {"origin": "0% 50%"}, out=gone(0, 260)),
    P("box", 8, 8, 204, 190, background="linear-gradient(180deg, color-mix(in srgb, away0 78%, #fff), away0 46%, color-mix(in srgb, away0 62%, #000) 50%, away0)", radius=16, in_=fade(180, 240), out=gone(0, 240)),
    P("logo", 26, 20, 168, 166, side="away", shadow="0 0 14px rgba(255,255,255,.35)", in_=late(260, 640, {"scale": .4, "swing": -70, "opacity": 0}), out=gone(0, 220)),
    txt("{first} {last}", 238, 8, 856, 84, 84, "LG", align="left", upper=True, squeeze=.6, in_=late(320, 620, {"x": -40, "opacity": 0}), out=gone(0, 180), **ME),
    P("box", 238, 92, 856, 3, background="linear-gradient(90deg, #ffffff, rgba(255,255,255,0))", in_=late(420, 760, {"scaleX": 0}) | {"origin": "0% 50%"}, out=gone(0, 180)),
    txt("{lately} |{figs}", 238, 98, 856, 56, 29, "Mont", align="left", upper=True, color="#c3cadf", sub=50, subFont="LG", subColor="#ffffff", squeeze=.5, in_=late(460, 760, {"x": -40, "opacity": 0}), out=gone(0, 160), **ME),
    txt("{more}", 238, 152, 856, 42, 28, "Mont", align="left", upper=True, color="#f3d98a", squeeze=.5, in_=late(560, 860, {"x": -40, "opacity": 0}), out=gone(0, 160), **ME),
]}
for id, kind in (("nba-nbc-tue", "tuesday"), ("nba-nbc-sun", "sunday"), ("nba-nbc-opening", "tip"), ("nba-peacock", "monday")):
    save(id, {"open": {"title": title(kind), "hold": hold(kind), "over": "city"}, "name": name})
