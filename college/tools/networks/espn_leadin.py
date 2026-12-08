# The ESPN family's lead-in bars (Alex 12-08: "the lead in graphic for sec
# network ... applies for espn and other espn affiliates as well", the ESPN
# open's screen recording, "the espn starting 5 graphic to use"): the
# matchup bar over the look at the building (with the game's own title row
# over it, or without), and each side's starters. Refs in project files
# college/lead-in/espn-family/refs/.
#
# THE MATCHUP BAR: units the Baylor-Texas frame's px x 2 from (164, 599) -
# 2096 wide, 322 tall with its title row, 280 without (SEC Network's, the
# title row's 21 frame rows out). The bar itself is the frame's, its glow
# split off for each team's color (espn_leadin_plate.py): each half of the
# bar in the team's ESPN color, lit (espn.py's teamColors, lit()), under
# the bar with its glow cut out. Lettering in Roboto Flex instances
# (fonts/RobotoFlex-LeadIn-*: the names wght 940 wdth 110 opsz 144, the
# rest 800/120, 600/115, 400/112 at opsz 36), fitted to the frame's. The
# network's mark in the middle (espn_leadin_marks.py).
#
# Its coming in, off the recording (60 fps): a red outline of the bar; a
# red glow from its middle out to its ends; the bar, red, the red fading;
# each team's color in from its end; the names out from behind the middle,
# the mark up from under it, the logos in (growing from their ends), the
# building and town down into the strip, the records out, the title up into
# its row - 1.1 s. Going: gray swept across it left to right, the whole of
# it shrinking a little, then fading - 0.7 s.
import os
HERE = os.path.dirname(os.path.abspath(__file__))

W = 2096
TITLED, PLAIN = 322, 280
LESS = TITLED - PLAIN            # the title row's rows out (from 68 down)
MID = W / 2
CAPR = 1456 / 2048               # Roboto Flex's capitals, of its size
LINE = 0.0137                    # a line's middle below its capitals', of the size
NAME, BOLD, MED, REG = ("Lead In Name", "Lead In Bold", "Lead In Medium", "Lead In Regular")
INK = "#f6f6f4"
EASE = "cubic-bezier(.16,.84,.3,1)"
fx = lambda x: (x - 164) * 2      # frame px to units
fy = lambda y: (y - 599) * 2

def P(show, x, y, w, h, **kw):
    return {"show": show, "x": round(x, 2), "y": round(y, 2), "w": round(w, 2), "h": round(h, 2), **kw}

def lit(c):
    den = "max(r, g, b, 255 - (max(r, g, b) - min(r, g, b)) * 6, 1)"
    return f"rgb(from {c} calc(r * 255 / {den}) calc(g * 255 / {den}) calc(b * 255 / {den}))"

def text(x, w, mid, cap, font, top=None, bottom=None, **kw):
    # capitals `cap` tall, their middle at `mid`; the box cut at `top` or
    # `bottom` if it must be (what slides in, from or to there)
    size = cap / CAPR
    c = mid + LINE * size
    half = (c - top) if top is not None else (bottom - c) if bottom is not None else size * 0.62
    return P("text", x, c - half, w, 2 * half, size=round(size, 2), font=font, color=kw.pop("color", INK), **kw)

def moves(*m, origin=None, inside=False):
    out = {"moves": [dict(t=t, **v) for t, v in m]}
    if origin:
        out["origin"] = origin
    if inside:
        out["inside"] = True
    return out

def slide(dx=0, dy=0, t0=0, t1=0, ease=EASE):
    return moves((0, {"x": dx, "y": dy}), (t0, {"x": dx, "y": dy, "ease": ease}), (t1, {"x": 0, "y": 0}), inside=True)

def tracks(origin=None, inside=False, **ts):
    # each of its own times, straight between them: one move at every time
    times = sorted({t for tr in ts.values() for t, _ in tr})
    def at(tr, t):
        for (t0, v0), (t1, v1) in zip(tr, tr[1:]):
            if t0 <= t <= t1:
                return v0 + (v1 - v0) * (t - t0) / (t1 - t0)
        return tr[0][1] if t < tr[0][0] else tr[-1][1]
    return moves(*[(t, {k: round(at(tr, t), 3) for k, tr in ts.items()}) for t in times], origin=origin, inside=inside)

SOFT = "cubic-bezier(.3,.6,.4,1)"

def matchup(titled, glow, wash, mark, strip, team_colors):
    H = TITLED if titled else PLAIN
    d = 0 if titled else LESS      # (what's under the title row, up)
    Y = lambda y: y - d
    R = 48                          # the top right corner (24 frame px)
    # (the teams' colors in from the bar's edge a little: never past its
    # rim, which is drawn smooth)
    shape = lambda side: ("inset(2px 0 2px 2px)" if side == "away"
                          else f"inset(2px 2px 2px 0 round 0 {R - 2}px 0 0)")
    pieces = []
    # The bar's color, before each team's comes in from its end.
    pieces.append(P("box", 0, 0, W, H, background="#1d1d20", radius=f"0 {R}px 0 0",
                    **{"in": moves((0, {"opacity": 0}), (380, {"opacity": 0}), (430, {"opacity": 1}))}))
    for side in ("away", "home"):
        x = 0 if side == "away" else MID
        to = "90deg" if side == "away" else "270deg"
        t0 = 790 if side == "away" else 850
        dx = -MID if side == "away" else MID
        wipe = moves((0, {"x": dx}), (t0, {"x": dx, "ease": "cubic-bezier(.35,.15,.55,1)"}), (1080, {"x": 0}), inside=True)
        for c in (f"{side}0", lit(f"{side}0")):
            pieces.append(P("box", x, 0, MID, H, clip=shape(side), **{"in": wipe},
                            background=f"linear-gradient({to}, {c} 80%, transparent 97%)"))
    # The bar, its glow cut out.
    pieces.append(P("image", 0, 0, W, H, image=glow, fit="fill",
                    **{"in": moves((0, {"opacity": 0}), (380, {"opacity": 0}), (440, {"opacity": 1}))}))
    # The red out from the middle - over what's behind till the bar's
    # there, then lighting the bar (its lines through it), dimming.
    grow = [(0, .2), (120, .2), (170, .24), (230, .29), (270, .32), (410, 1.15), (470, 1.5)]
    over = [(0, 0), (380, 0), (430, .9), (550, .62), (700, .38), (780, .27), (900, .08), (1000, 0)]
    before = [(0, 0), (120, 0), (170, .85), (230, 1), (380, 1), (480, 0)]
    for o, blend in ((over, "screen"), (before, None)):
        pieces.append(P("image", 0, 0, W, H, image=wash, fit="fill", radius=f"0 {R}px 0 0",
                        **({"blend": blend} if blend else {}),
                        **{"in": tracks(origin="50% 50%", inside=True, scaleX=grow, opacity=o)}))
    pieces.append(P("box", 0, 0, W, H, opacity=0, radius=f"0 {R}px 0 0", border="3px solid #ff3344",
                    **{"in": moves((0, {"opacity": 0}), (30, {"opacity": 0}), (80, {"opacity": 1}), (380, {"opacity": 1}),
                                   (460, {"opacity": 0}))}))
    # The title, up into its row.
    if titled:
        pieces.append(text(100, W - 200, fy(621.9), 26, BOLD, bottom=fy(633), align="center", upper=True,
                           text="{title}", spacing=0.8, **{"in": slide(dy=50, t0=990, t1=1070)}))
    for side in ("away", "home"):
        away = side == "away"
        at = lambda x, w: x if away else 2 * MID - x - w
        # The logo, growing from the bar's end; its reflection in the line
        # under the panel (the frame's: the logo upside down, faint).
        lx, ly, lw, lh = at(31, 184), Y(96), 184, 152
        grow = lambda o: moves((0, {"opacity": 0, "scale": 0.62}), (850, {"opacity": 0, "scale": 0.62, "ease": "ease-out"}),
                               (1000, {"opacity": o, "scale": 0.93, "ease": "ease-out"}), (1100, {"opacity": o, "scale": 1}),
                               origin="0% 50%" if away else "100% 50%")
        pieces.append(P("logo", lx, ly, lw, lh, side=side, **{"in": grow(1)}))
        line = Y(251)
        pieces.append(P("logo", lx, 2 * line - (ly + lh), lw, lh, side=side, flip=True, blur=1.2, opacity=0.42,
                        clip=f"inset(0 0 {lh - 17}px 0)", **{"in": grow(0.42)}))
        # The name, out from behind the middle - its rank before it, small.
        # (Names too long for their room - 415, off W&M's at SEC Network -
        # are squeezed, then made smaller, both names as the tighter fit:
        # W&M and Ole Miss both 0.82 the size, 0.65 as wide.)
        box = (at(404, 444), 444)
        pad = [0, 29] if away else [32, 0]
        pieces.append(text(box[0], box[1], Y(fy(675.65)), 59.8, NAME, side=side, align="right" if away else "left", pad=pad,
                           upper=True, text="{poll}{region}", squeeze=0.65, together="names",
                           sub=35, subFont=REG, subGap=12, shadow="0 2px 8px rgba(0,0,0,.55)",
                           **{"in": slide(dx=box[1] if away else -box[1], t0=780 if away else 880, t1=960 if away else 1060)}))
        box = (at(220, 628), 628)
        # Its record (in conference play, the conference), under the name -
        # not under the rank.
        pieces.append(text(box[0], box[1], Y(fy(703.7)), 22.8, REG, side=side, align="right" if away else "left",
                           pad=[0, 25] if away else [32, 0], upper=True, spacing=3.3,
                           text="{rec} ({conf})" if away else "{pollRoom}{rec} ({conf})", sub=35, subFont=REG, subGap=12,
                           shadow="0 2px 6px rgba(0,0,0,.5)",
                           **{"in": slide(dx=box[1] if away else -box[1], t0=975, t1=1090)}))
    # The network's mark, up from under the middle.
    pieces.append(P("image", 898, Y(62), 300, 210, image=mark, fit="fill", **{"in": slide(dy=210, t0=800, t1=1040, ease=SOFT)}))
    # The building and its town, down into the strip.
    pieces.append(text(100, W - 200, Y(fy(745.2)), 21.6, BOLD, top=Y(fy(735)), align="center", upper=True,
                       text=strip, subFont=REG, spacing=1.3, **{"in": slide(dy=-44, t0=920, t1=1020, ease=SOFT)}))
    # Going: gray across it.
    pieces.append(P("box", 0, 0, W, H, opacity=0, radius=f"0 {R}px 0 0",
                    background="linear-gradient(90deg, rgba(153,153,153,.75) 86%, rgba(153,153,153,0))",
                    out=moves((0, {"opacity": 1, "scaleX": 0}), (280, {"opacity": 1, "scaleX": 1}), origin="0 50%")))
    return {
        "width": W, "height": H,
        # Off the 16:9 picture: 0.763 of its width, 0.0131 of it up off the
        # bottom, centered.
        "span": 0.763, "bottom": 0.0131, "place": "center",
        "font": BOLD,
        "teamColors": team_colors,
        "pieces": pieces,
        "out": moves((0, {}), (300, {"opacity": 1, "scale": 0.97}), (430, {"opacity": 1, "scale": 0.94}),
                     (700, {"opacity": 0, "scale": 0.9}), origin="50% 50%"),
    }

# THE STARTERS BAR: units ESPN's Florida starters frame's px (its top at
# 204; the men over it from 0), laid out as Chicago State's (Alex's frame,
# the whole picture: the bar 2395 across), the bar Florida's with its glow
# split off (espn_starters_plate.py); each of the five's head over his
# column, cut off at the panel's top; his number in a tab as wide as it, his
# first name over his last, his class and height under them - their sizes
# and rows Chicago State's. Lettering in the matchup bar's Roboto Flex
# (names too long for 267 squeezed, as Chicago State's are).
ST_W, ST_H = 2395, 422
LEFTS = (568, 914, 1275, 1636, 1997)          # each man's words
MIDS = (710.5, 1071.5, 1432.5, 1793.5, 2154.5)  # his column's middle (361 apart)
# His picture, square, over his column: as ESPN frames theirs (Florida's and
# Chicago State's), his head 8.4 of its radius across it (crown to chin ~140,
# a face ~100 across) and where his jaw meets his neck halfway down, at 166
# (his chin ~176, a little over the bar's top at 204); room over him for any
# hair. Cut off at the panel's top: his neck and his jersey's top over the
# bar's top strip, as theirs are.
HEAD = 460
HEAD_Y = -64
HEAD_SPAN, HEAD_CHIN = 8.4, 0.5
PANEL = 233                                   # the panel's top, that cuts him off

def starters(glow, team_colors):
    R = 26
    pieces = []
    bar = lambda **kw: P("box", 0, 204, ST_W, 217.5, radius=f"0 {R}px 0 0", **kw)
    fade = lambda t0, t1: {"in": moves((0, {"opacity": 0}), (t0, {"opacity": 0}), (t1, {"opacity": 1}))}
    # The team's color, under the bar with its glow cut out.
    for c in ("away0", lit("away0")):
        pieces.append(bar(background=c, clip=f"inset(2px 2px 2px 2px round 0 {R - 2}px 0 0)", **fade(0, 220)))
    pieces.append(P("image", 0, 203, ST_W, 220, image=glow, fit="fill", **fade(0, 220)))
    # Each man up from behind the panel.
    for i, m in enumerate(MIDS):
        t0 = 260 + i * 70
        pieces.append(P("head", m - HEAD / 2, HEAD_Y, HEAD, HEAD, slot=i, headSpan=HEAD_SPAN, headChin=HEAD_CHIN,
                        clip=f"inset(0 0 {HEAD_Y + HEAD - PANEL}px 0)",
                        **{"in": moves((0, {"y": 300}), (t0, {"y": 300, "ease": EASE}), (t0 + 380, {"y": 0}), inside=True)}))
    # The team's logo, and its name over STARTERS.
    pieces.append(P("logo", 22, 250, 176, 120, side="away",
                    **{"in": moves((0, {"opacity": 0, "scale": 0.7}), (180, {"opacity": 0, "scale": 0.7, "ease": "ease-out"}),
                                   (420, {"opacity": 1, "scale": 1}), origin="50% 50%")}))
    # (squeezed together to fit, Chicago State's 0.67)
    for mid, words, t0 in ((290, "{region}", 240), (336, "STARTERS", 300)):
        pieces.append(text(219, 243, mid, 31.9, BOLD, side="away", upper=True, text=words, spacing=-0.5, squeeze=0.6,
                           together="team",
                           shadow="0 2px 6px rgba(0,0,0,.5)", **{"in": slide(dx=-236, t0=t0, t1=t0 + 260)}))
    for i, L in enumerate(LEFTS):
        t0 = 320 + i * 70
        # His number, in its tab on the panel's top.
        pieces.append(P("text", L + 2, 210, 140, 36, size=round(21 / CAPR, 2), font=MED, color=INK, slot=i,
                        text="{number}", hug=[19, 19], background="#0b0c10", border="2px solid rgba(186,188,196,.85)",
                        radius=5, **{"in": moves((0, {"opacity": 0, "y": 14}), (t0, {"opacity": 0, "y": 14, "ease": EASE}),
                                                 (t0 + 300, {"opacity": 1, "y": 0}))}))
        # His names; his class and height.
        for mid, cap, font, words, sp, dt in ((282, 24.8, MED, "{first}", 1.4, 40), (318.4, 30.2, BOLD, "{last}", 0, 80)):
            pieces.append(text(L, 267, mid, cap, font, slot=i, upper=True, text=words, spacing=sp, squeeze=0.6,
                               shadow="0 2px 6px rgba(0,0,0,.45)",
                               **{"in": moves((0, {"opacity": 0, "x": -70}), (t0 + dt, {"opacity": 0, "x": -70, "ease": EASE}),
                                              (t0 + dt + 300, {"opacity": 1, "x": 0}), inside=True)}))
        pieces.append(text(L, 267, 386.7, 23, BOLD, slot=i, text="{CLASS}|\u2009{height}", subFont=REG, spacing=-0.4,
                           squeeze=0.6,
                           **{"in": moves((0, {"opacity": 0}), (t0 + 160, {"opacity": 0}), (t0 + 400, {"opacity": 1}))}))
    # Going: gray across it, as the matchup bar.
    pieces.append(bar(opacity=0, background="linear-gradient(90deg, rgba(153,153,153,.75) 86%, rgba(153,153,153,0))",
                      out=moves((0, {"opacity": 1, "scaleX": 0}), (280, {"opacity": 1, "scaleX": 1}), origin="0 50%")))
    return {
        "width": ST_W, "height": ST_H,
        # Off Chicago State's frame: the bar 0.989 of the picture across,
        # 0.007 of it up off its bottom.
        "span": 0.989, "bottom": 0.007, "place": "center",
        "font": BOLD,
        "teamColors": team_colors,
        "pieces": pieces,
        "out": moves((0, {}), (300, {"opacity": 1, "scale": 0.985}), (430, {"opacity": 1, "scale": 0.97}),
                     (700, {"opacity": 0, "scale": 0.95}), origin="50% 75%"),
    }

def lead_in(data, mark, strip, team_colors):
    fonts = [{"name": n, "src": data(f"fonts/RobotoFlex-LeadIn-{f}.woff2", "font/woff2")}
             for n, f in ((NAME, "Name"), (BOLD, "Bold"), (MED, "Medium"), (REG, "Regular"))]
    m = data(mark, "image/png")
    w = data("espn-li-wash.webp", "image/webp")
    bars = {
        "matchupTitled": matchup(True, data("espn-li-glow-t.webp", "image/webp"), w, m, strip, team_colors),
        "matchup": matchup(False, data("espn-li-glow.webp", "image/webp"), w, m, strip, team_colors),
        "starters": starters(data("espn-st-glow.webp", "image/webp"), team_colors),
    }
    for b in bars.values():
        b["fonts"] = fonts
    return bars
