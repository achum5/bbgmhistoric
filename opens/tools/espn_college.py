# ESPN'S COLLEGE BASKETBALL OPENING (and SEC Network's and ACC Network's, the
# same with their own marks), off Alex's recording of Duke at Florida
# (12-2025-26, project files espn-duke-florida-2.mov; k.jpg's times): a red
# set, half a ring and dashes round a white ball that comes up to the lens; a
# black ball down in black cloth, the network's mark on it and two brushed
# arrows; the ball up against a black court stood on end, red strokes out from
# behind it, the show's badge on it. Then the badge up to the top, the two
# teams' balls out from behind it, a brushed AT between - and it parts on the
# arena, the balls' logos going by the lens.
from olib import *

T1, T2, MS = 850, 1700, 3400
cut_in = lambda t: mv((0, {"opacity": 0}), (t - 1, {"opacity": 0}), (t, {"opacity": 1}))


def only(t0, t1, *ms, **k):
    # there from t0 to t1, moving as `ms` say meanwhile
    out = []
    if t0 > 0:
        out += [(0, {**ms[0][1], "opacity": 0}), (t0 - 1, {**ms[0][1], "opacity": 0})]
    out += [(t, {**m, **({"opacity": 1} if i == 0 else {})}) for i, (t, m) in enumerate(ms)]
    last = {a: b for a, b in ms[-1][1].items() if a != "ease"}
    return mv(*out, (t1, last), (t1 + 1, {**last, "opacity": 0}), **k)


SMALL = lambda s, x, y, col, **k: txt(s, x - 200, y, 400, 24, 17, "Opens Condensed", color=col, spacing=1.5, bleeds=True, **k)


def opening(x):
    X = 960; BY = 545
    title = [
        # the red set
        img("esp-red", -60, -34, 2040, 1148, fit="cover", bleeds=True, in_=only(0, T1, (0, {"scale": 1.0}), (T1 - 1, {"scale": 1.08}))),
        img("esp-ring", X - 505, 540 - 505, 1010, 1010, bleeds=True, in_=only(0, T1, (0, {"turn": -30, "scale": .94}), (420, {"turn": 4, "scale": 1, "ease": EIN}), (T1 - 1, {"turn": 60, "scale": 1.9}))),
        *[SMALL("COLLEGE BASKETBALL", cx, cy, "#1a1a1c", in_=only(0, T1 - 200, (0, {"y": 0}), (400, {"y": 0}))) for cx in (440, 960, 1480) for cy in (70, 990)],
        img("esp-ball-white", X - 250, 540 - 250, 500, 500, bleeds=True, in_=only(0, T1, (0, {"scale": .86, "turn": -8}), (430, {"scale": 1.0, "turn": 0, "ease": EIN}), (T1 - 1, {"scale": 4.6, "turn": 6}))),
        img("esp-seal" + x, X - 155, 540 - 158, 310, 310, bleeds=True, in_=only(0, T1, (0, {"scale": .86, "turn": -8}), (430, {"scale": 1.0, "turn": 0, "ease": EIN}), (T1 - 1, {"scale": 4.6, "turn": 6}))),
        # down in the cloth
        img("esp-cloth", 0, 0, W, H, fit="cover", bleeds=True, in_=only(T1, T2, (T1, {"scale": 1.32, "ease": "cubic-bezier(.1,.7,.4,1)"}), (T1 + 450, {"scale": 1.1}), (T2 - 1, {"scale": 1.05}), origin="50% 53%")),
        (img("esp-mark", X - 250, 510, 500, 133, bleeds=True, in_=late(T1 + 60, T1 + 330, {"scale": 1.5, "opacity": 0})) if not x else
         img("esp-mark" + x, X - 270, 400, 540, 354, bleeds=True, in_=late(T1 + 60, T1 + 330, {"scale": 1.5, "opacity": 0}))),
        img("esp-arrow", X + 160, 190, 250, 338, bleeds=True, in_=mv((0, {"opacity": 0}), (T1 + 90, {"opacity": 0, "turn": 50, "ease": E}), (T1 + 420, {"opacity": 1, "turn": 4}), (T2, {"turn": -6}), origin="-60% 105%")),
        img("esp-arrow", X - 410, 620, 250, 338, bleeds=True, turn=180, in_=mv((0, {"opacity": 0}), (T1 + 90, {"opacity": 0, "turn": 50, "ease": E}), (T1 + 420, {"opacity": 1, "turn": 4}), (T2, {"turn": -6}), origin="160% -5%")),
        # up against the wall
        img("esp-wall", 0, 0, W, H, fit="cover", bleeds=True, in_=mv((0, {"opacity": 0}), (T2 - 1, {"opacity": 0, "scale": 1.25}), (T2, {"opacity": 1, "scale": 1.25, "ease": E}), (T2 + 700, {"scale": 1.12}), (MS, {"scale": 1.08}))),
        img("esp-streaks", -240, -135, 2400, 1350, bleeds=True, in_=mv((0, {"opacity": 0}), (T2 + 80, {"opacity": 0, "scale": .25, "ease": "cubic-bezier(.1,.8,.4,1)"}), (T2 + 160, {"opacity": 1, "scale": .55, "ease": "cubic-bezier(.1,.8,.4,1)"}), (T2 + 800, {"opacity": 1, "scale": 1.02}), (MS - 300, {"opacity": 0, "scale": 1.14}))),
        img("esp-ball-black", X - 500, BY - 500, 1000, 1000, bleeds=True, in_=mv((0, {"opacity": 0}), (T2 - 1, {"opacity": 0, "scale": .62, "turn": -14}), (T2, {"opacity": 1, "scale": .62, "turn": -14, "ease": E}), (T2 + 620, {"scale": .96, "turn": 0}), (MS, {"scale": 1.0, "turn": 2}))),
        img("esp-badge" + x, X - 480, BY - 330, 960, 680, bleeds=True, in_=late(T2 + 160, T2 + 620, {"scale": .5, "scaleX": .3, "opacity": 0}, {"scale": 1, "opacity": 1})),
    ]
    BALL = 530
    hold = [
        *[img("esp-wall", 0, 0, W, H, fit="cover", clip=c, bleeds=True, in_=mv((0, {"scale": 1.08}), (900, {"scale": 1.08})),
              out=mv((0, {"scale": 1.08, "x": 0, "ease": EIN}), (520, {"scale": 1.08, "x": dx}))) for c, dx in (("inset(0 49.95% 0 0)", -1150), ("inset(0 0 0 49.95%)", 1150))],
        img("esp-ball-black", X - 500, BY - 500, 1000, 1000, bleeds=True, in_=mv((0, {"opacity": 1, "scale": 1, "ease": E}), (380, {"opacity": 0, "scale": .7})), out=mv((0, {"opacity": 0}), (1, {"opacity": 0}))),
    ]
    for s, cx, way in (("home", 1412, 1), ("away", 508, -1)):
        go = lambda t0, sc: mv((0, {"x": -way * 330, "scale": 1.32, "opacity": 0}), (t0, {"x": -way * 330, "scale": 1.32, "opacity": 0}), (t0 + 60, {"x": -way * 330, "scale": 1.32, "opacity": 1, "ease": E}), (t0 + 620, {"x": 0, "scale": 1, "opacity": 1}))
        by = lambda dx, sc: mv((0, {"x": 0, "scale": 1, "ease": EIN}), (480, {"x": way * dx, "scale": sc}))
        hold += [
            P("box", cx - BALL / 2 + 2, 560 - BALL / 2 + 2, BALL - 4, BALL - 4, background=f"{s}0", radius=999, bleeds=True, in_=go(40, 1), out=by(1100, 1.5)),
            img("esp-ball-shade", cx - BALL / 2, 560 - BALL / 2, BALL, BALL, bleeds=True, in_=go(40, 1), out=by(1100, 1.5)),
            P("logo", cx - 165, 560 - 165, 330, 330, side=s, shadow="0 6px 10px rgba(0,0,0,.45)", bleeds=True, in_=late(150, 640, {"x": -way * 420, "scale": 1.7, "opacity": 0}), out=by(1300, 2.6), loop=drift(6000, {"scale": 1}, {"scale": 1.045})),
            txt("{poll}", cx - 250, 418, 90, 56, 1, "Opens Name", side=s, align="right", sub=46, subFont="Opens Name", shadow="0 2px 6px rgba(0,0,0,.6)", bleeds=True, in_=fade(560, 200), out=gone(0, 160)),
        ]
    hold += [
        img("esp-badge" + x, X - 264, 100, 528, 374, bleeds=True, in_=mv((0, {"y": BY - 330 - 100 + 153, "scale": 1.818, "ease": EIO}), (520, {"y": 0, "scale": 1})), out=gone(0, 260, scale=.6)),
        img("esp-oval", X - 108, 506, 216, 100, bleeds=True, in_=late(620, 860, {"scaleX": .2, "opacity": 0}, {"scaleX": 1, "opacity": 1}), out=gone(0, 160)),
        txt("AT", X - 60, 530, 120, 52, 44, "Opens Name", color="#ee1230", bleeds=True, in_=fade(560, 160), out=gone(0, 160)),
        *[SMALL("COLLEGE BASKETBALL", X, cy, "#c8142f", in_=fade(500, 200), out=gone(0, 160)) for cy in (72, 988)],
    ]
    fonts = [woff("Opens Name", "Saira:wdth,wght@88,800"), woff("Opens Condensed", "Saira:wdth,wght@75,800")]
    base = {"font": "Opens Name", "fonts": fonts, "background": "#0b0b0c"}
    hold_ = scene(hold, **{**base}); del hold_["background"]
    return {"title": scene(title, ms=MS, **base), "hold": hold_}


for id, x in (("college-espn", ""), ("college-sec-network", "-sec"), ("college-acc-network", "-acc")):
    save(id, {"open": opening(x)})
