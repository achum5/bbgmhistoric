# CBS's college bug (2025-26 look), from Alex's Louisville at Ball State
# frame (12-06; refs in project files college/score-bugs/refs/). Units: the
# 1080-wide frame's px x 2.5 from (80, 516) - the bug 2275 x 103. Chrome:
# cbs_plate.py (the frame, the eye, the clock section); each team's panel a
# box in its color, shaded darker toward the foot as on TV; the lettering,
# logos, timeouts and possession on top. Home's panel is away's, 344 frame
# px over (TV's, not mirrored).
import base64, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else os.path.join(HERE, '..', '..', 'networks', 'cbs.json')
INLINE = '--inline' in sys.argv
ART = os.path.join(HERE, '..', '..', 'networks', 'art')
BASE = 'https://raw.githubusercontent.com/achum5/bbgmhistoric/main/college/networks/art/'

def data(path, kind):
    raw = open(os.path.join(HERE, path), 'rb').read()
    if INLINE:
        return f"data:{kind};base64," + base64.b64encode(raw).decode()
    os.makedirs(ART, exist_ok=True)
    name = os.path.basename(path)
    open(os.path.join(ART, name), 'wb').write(raw)
    return BASE + name

X = lambda x: round((x - 80) * 2.5, 2)
Y = lambda y: round((y - 516) * 2.5, 2)
# (Roboto's capitals are 0.711 of its size; sizes from cap heights in frame px.)
cap = lambda px: round(px * 2.5 / 0.711, 1)
R, M, B = "Roboto Regular", "Roboto Medium", "Roboto Bold"
INK = "#ffffff"

def P(show, x, y, w, h, **kw):
    return {"show": show, "x": round(x, 2), "y": round(y, 2), "w": round(w, 2), "h": round(h, 2), **kw}

def T(show, left, right, cap_top, cap_bottom, h, **kw):
    # Lettering whose capitals stand from cap_top to cap_bottom (frame px),
    # in a box from left to right, centered on them.
    mid = Y((cap_top + cap_bottom) / 2)
    return P(show, X(left), mid - h / 2, X(right) - X(left), h, **kw)

SHIFT = 344
pieces = [
    T("period", 812, 860, 529.7, 546.0, 70, color=INK, size=cap(16.3), font=B, align="center",
      ordinal="small", sub=cap(10), upper=True),
    T("clock", 868, 944, 529.7, 546.3, 70, color=INK, size=cap(16.6), font=B, align="center"),
    T("shotClock", 948.5, 984.5, 531.3, 544.7, 60, color=INK, size=cap(13.4), font=R, align="center"),
]
for side, dx in (("away", 0), ("home", SHIFT)):
    def x(v):
        return v + dx
    pieces += [
        # The panel, its team's color going darker to the foot.
        P("box", X(x(121.5)), Y(518.6), X(461) - X(121.5), Y(555.6) - Y(518.6),
          background=f"linear-gradient(180deg, rgba(255,255,255,.04), rgba(0,0,0,0) 18%, rgba(0,0,0,.31)), {side}0"),
        P(f"{side}Logo", X(x(124)), Y(519), X(182) - X(124), Y(555.5) - Y(519)),
        T(f"{side}Region", x(190), x(366), 523.7, 538.7, 60, color=INK, size=cap(15), font=M, align="left",
          upper=True, text="{poll}  {region}", sub=cap(8.3), subWeight=500, letters=13),
        T(f"{side}Record", x(340), x(389.7), 530.4, 539.0, 34, color=INK, size=cap(8.6), font=M, align="right"),
        T(f"{side}Ball", x(350), x(390), 544.5, 551.9, 34, color=INK, size=cap(7.4), font=M, align="right", text="POSS"),
        T(f"{side}Fouls", x(254.7), x(330), 544.5, 551.9, 34, color=INK, size=cap(7.4), font=M, align="left", text="FOULS: {n}"),
        P(f"{side}Timeouts", X(x(189.2)), Y(545.4), 137.5, 15, color=INK, off="rgba(255,255,255,.22)", spacing=5.4),
        T(f"{side}Score", x(400), x(457.8), 527.75, 551.75, 100, color=INK, size=cap(24), font=B, align="right"),
    ]

bug = {
    "width": 2275, "height": 103,
    # 910 of the frame's 1080 px; up off the foot as on CBS itself (the
    # March Madness frame, no ticker under it); centered.
    "span": 0.8426, "bottom": 0.03, "place": "center",
    "image": data("cbs-plate.webp", "image/webp"),
    "shadow": "none", "font": M,
    "fonts": [{"name": R, "src": data("fonts/Roboto-Regular.woff2", "font/woff2")},
              {"name": M, "src": data("fonts/Roboto-Medium.woff2", "font/woff2")},
              {"name": B, "src": data("fonts/Roboto-Bold.woff2", "font/woff2")}],
    "timeouts": 4,
    "pieces": pieces,
}
net = {
    "network": "CBS",
    "logo": data("cbs-logo.png", "image/png"),
    "scoreBug": bug,
}
json.dump(net, open(OUT, 'w'), separators=(',', ':'))
print(OUT, os.path.getsize(OUT))
