# ESPN's college bug (2025-26 look), from Alex's Duke at Florida frames
# (12-06; refs in project files college/score-bugs/refs/). Units: the
# frame's px, from (91, 49) - the bug 2304 x 328. Its chrome is the frame
# itself with what changes taken out (espn_plate.py, espn_cut.py ->
# espn-plate.webp), its glow split off for each team's color (espn_glow.py
# -> espn-base.webp, espn-glow.webp; espn_colors.py -> ../../networks/
# espn-colors.csv); the lettering, logos, timeouts and possession on top.
import base64, csv, json, os, sys
from espn_leadin import lead_in
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else os.path.join(HERE, '..', '..', 'networks', 'espn.json')
# Pictures and fonts as links to their copies in networks/art/ (written in
# with --inline, for a test before they're pushed).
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

def P(show, x, y, w, h, **kw):
    return {"show": show, "x": x, "y": y, "w": w, "h": h, **kw}

W, H = 2304, 328
MID = 1152          # the bar's middle (frame x 1243)
K = "Roboto Black"
B = "Roboto Bold"
INK = "#f5f5f7"
DARK = "#1b1b1f"
# (Roboto's capitals are 0.711 of its size.)
cap = lambda px: round(px / 0.711, 1)

def mirror(x, w):
    return 2 * MID - x - w

# Each team's glow (espn_glow.py): its half of the bar in its color, lit to
# full brightness (c / max(c), a gray less so - espn_colors.py's lit), under
# the bar with the glow cut out of it. (The plain color first: where a
# browser can't light it, the glow in the color as it is.)
def lit(c):
    den = f"max(r, g, b, 255 - (max(r, g, b) - min(r, g, b)) * 6, 1)"
    return f"rgb(from {c} calc(r * 255 / {den}) calc(g * 255 / {den}) calc(b * 255 / {den}))"
u = lambda n: f"{n / W * 100:.4g}cqw"
TOP = 70            # the glow picture's rows: the bar's, from just above its rim
# (Cut to the bar: from 75.5 down, 0.5 in from its ends, its top corners
# round - 9 on the left, 34 on the right.)
CLIP = {"away": f"inset({u(5.5)} 0 0 {u(0.5)} round {u(9)} 0 0 0)",
        "home": f"inset({u(5.5)} {u(0.5)} 0 0 round 0 {u(34)} 0 0)"}
pieces = []
for side in ("away", "home"):
    x = 0 if side == "away" else MID
    pieces += [P("box", x, TOP, MID, H - TOP, background=f"{side}0", clip=CLIP[side]),
               P("box", x, TOP, MID, H - TOP, background=lit(f"{side}0"), clip=CLIP[side])]
pieces += [
    P("image", 0, TOP, W, H - TOP, image=data("espn-glow.webp", "image/webp"), fit="fill"),
    # The strip: what kind of game it is.
    P("series", 60, 2, 2184, 74, color=INK, size=cap(37.5), font=K, align="center", upper=True, letters=52),
    # (Each in a room taller than its figures, the same middle: a room as
    # tall as them cut their tops off - Alex 12-07.)
    P("period", 899, 125, 128, 70, color=DARK, size=cap(37), font=B, align="center", ordinal="sup"),
    P("clock", 1027, 117, 249, 80, color=DARK, size=cap(52.5), font=K, align="center"),
    P("shotClock", 1290, 125, 100, 70, color=DARK, size=cap(37), font=B, align="center"),
]
for side in ("away", "home"):
    def at(x, w):
        return x if side == "away" else mirror(x, w)
    align = "left" if side == "away" else "right"
    pieces += [
        P(f"{side}Region", at(48, 560), 100, 560, 50, color=INK, size=cap(37.5), font=K, align=align,
          upper=True, text="{poll} {region}", sub=cap(37.5), subWeight=700, letters=17),
        P(f"{side}Logo", at(36, 200), 170, 200, 136),
        P(f"{side}Score", at(603, 220), 100, 220, 170, color=INK, size=cap(122.5), font=K, align="center"),
        P(f"{side}Timeouts", at(591, 238), 275, 238, 13.5, color="#f2f2f2", off="rgba(255,255,255,.2)", spacing=23.3, italic=True),
        P(f"{side}Bonus", at(450, 130), 262, 130, 40, color=INK, size=cap(20), font=K, align="right" if side == "away" else "left", text="BONUS"),
        # The possession arrow's box, its point toward the team.
        P(f"{side}Ball", at(876, 53), 252, 53, 38, color=DARK, background="#f2f2f2", size=cap(21), font=K, align="center", text="P",
          clip="polygon(22% 0, 100% 0, 100% 100%, 22% 100%, 0 50%)" if side == "away" else
               "polygon(0 0, 78% 0, 100% 50%, 78% 100%, 0 100%)"),
    ]

bug = {
    "width": W, "height": H,
    # Measured off the 16:9 picture (ScreenRecording frame 8): 0.5461 of
    # its width, 0.0136 of it up off the bottom, centered.
    "span": 0.5461, "bottom": 0.0136, "place": "center",
    "image": data("espn-base.webp", "image/webp"),
    "shadow": "none", "font": K,
    "fonts": [{"name": K, "src": data("fonts/Roboto-Black.woff2", "font/woff2")},
              {"name": B, "src": data("fonts/Roboto-Bold.woff2", "font/woff2")}],
    "timeouts": 4,
    # The colors ESPN shows each school in, by its abbreviation (espn_colors.py).
    "teamColors": {r['abbrev']: [r['bug']] for r in csv.DictReader(open(os.path.join(HERE, '..', '..', 'networks', 'espn-colors.csv')))},
    "pieces": pieces,
}
net = {
    "network": "ESPN",
    # (The pro file's ESPN mark, on previews and the game's header.)
    "logo": "https://raw.githubusercontent.com/achum5/bbgmhistoric/main/bugs/5395b8340572a612.png",
    "top": True,
    "tourneys": ["second"],
    "scoreBug": bug,
    # Its lead-in bars (espn_leadin.py): its strip the building, a dash,
    # the town.
    "leadIn": lead_in(data, "espn-li-mark.png", "{arena} -|{city}, {state}", bug["teamColors"]),
}
json.dump(net, open(OUT, 'w'), separators=(',', ':'))
print(OUT, os.path.getsize(OUT))
