# FOX's college bug (2025-26 look), from Alex's Michigan at Illinois
# recording (12-06; refs in project files college/score-bugs/refs/
# fox-michigan-illinois/). Units: the 1920-wide frame's px from (112, 928) -
# the bug 1697 x 130. Chrome: fox_plate.py (the strip, the chrome ends, the
# clock's white box); each team's panel a box in its color with the weave
# laid over it ("overlay"), its score's end darker, streaks of its second
# color behind its logo; the lettering, logos and possession on top. Home's
# side is away's mirrored about the middle (frame x 959.5).
import base64, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else os.path.join(HERE, '..', '..', 'networks', 'fox.json')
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

OX, OY = 112, 928
MID = 959.5 - OX
# Saira at three widths (its variable font, instanced): the names 77.5,
# the strip, clock and period 117.5, the scores 62.5 - each measured
# against the frame's lettering.
N, WD, SC = "FOX Saira Name", "FOX Saira Wide", "FOX Saira Score"
CAP = 0.688                     # Saira's capitals, of its size
cap = lambda px: round(px / CAP, 1)
INK = "#ffffff"
NAVY = "#212c45"

def P(show, x, y, w, h, **kw):
    # x, y in frame px; w, h in px.
    return {"show": show, "x": round(x - OX, 2), "y": round(y - OY, 2), "w": round(w, 2), "h": round(h, 2), **kw}

def T(show, cx, cap_top, cap_bottom, w, h, **kw):
    # Lettering centered at frame x cx, its capitals from cap_top to cap_bottom.
    mid = (cap_top + cap_bottom) / 2
    return P(show, cx - w / 2, mid - h / 2, w, h, **kw)

def mirror(x, w):
    # A frame x and width, mirrored about the middle.
    return 2 * 959.5 - x - w

# (The score's letters white over their top 46%, grey below, as FOX's.)
SCORE = "linear-gradient(180deg, #f8fcfe 0%, #f8fcfe 46%, #bcc0c6 47%, #bcc0c6 100%)"

TEXTURE = data("fox-texture.webp", "image/webp")
pieces = [
    T("clock", 917.5, 943.75, 971.25, 130, 40, color=NAVY, size=cap(27.5), font=WD, align="center"),
    T("shotClock", 1032, 943.75, 971.25, 50, 40, color="#b0060f", size=cap(27.5), font=WD, align="center"),
    T("period", 960, 991, 1015, 240, 36, color=NAVY, size=cap(24), font=WD, align="center", upper=True,
      text="{n}{th} HALF"),
]
STREAKS = [
    # (the streak's two ends' middles, in frame px, and its width)
    ((121, 933), (178, 997), 6),
    ((121, 951), (166, 1001), 2.6),
    ((131, 933), (196, 1006), 2.2),
]
for side in ("away", "home"):
    def at(x, w):
        return (x, w) if side == "away" else (mirror(x, w), w)
    def box(show, x, y, w, h, **kw):
        xx, ww = at(x, w)
        return P(show, xx, y, ww, h, **kw)
    def text(show, cx, cap_top, cap_bottom, w, h, **kw):
        xx, ww = at(cx - w / 2, w)
        return T(show, xx + ww / 2, cap_top, cap_bottom, ww, h, **kw)
    streaks = []
    for (x0, y0), (x1, y1), sw in STREAKS:
        bx0, bx1 = min(x0, x1) - sw, max(x0, x1) + sw
        by0, by1 = min(y0, y1), max(y0, y1)
        bw, bh = bx1 - bx0, by1 - by0
        def pct(x, y):
            px = (x - bx0) / bw * 100
            if side == "home":
                px = 100 - px
            return f"{px:.1f}% {(y - by0) / bh * 100:.1f}%"
        poly = [pct(x0 - sw / 2, y0), pct(x0 + sw / 2, y0), pct(x1 + sw / 2, y1), pct(x1 - sw / 2, y1)]
        streaks.append(box("box", bx0, by0, bw, bh, background=f"{side}1", clip=f"polygon({', '.join(poly)})"))
    pieces += [
        box("box", 121, 930, 713, 99.5, background=f"{side}0"),
        box("image", 121, 935, 713, 89, image=TEXTURE, fit="fill", blend="overlay"),
        # The score's end of the panel, darker.
        box("box", 655, 930, 179, 99.5, background="rgba(0,0,0,.31)"),
        # The clock box's shadow on it.
        box("box", 822, 930, 12, 99.5, background="linear-gradient(90deg, rgba(0,0,0,0), rgba(0,0,0,.5))"
            if side == "away" else "linear-gradient(270deg, rgba(0,0,0,0), rgba(0,0,0,.5))"),
        *streaks,
        box(f"{side}Logo", 129, 936, 160, 88),
        text(f"{side}Region", 462.5, 960, 1001, 385, 60, color=INK, size=cap(41), font=N, align="center",
             upper=True, text="{poll} {region}", sub=cap(25), subWeight=700, subRaise=13.5, letters=14),
        text(f"{side}Score", 737.5, 945, 1012.5, 150, 67.5, color=SCORE, size=cap(67.5), font=SC, align="center"),
        # The possession arrow, pointing out to the team.
        box(f"{side}Ball", 801, 964.3, 29, 29, color="#ecd41a", **({"rotate": 180} if side == "away" else {})),
        text(f"{side}Record", 209, 1037.5, 1052.5, 190, 24, color=INK, size=cap(15), font=WD, align="center",
             text="{rec}, {crec}"),
        text(f"{side}Timeouts", 470, 1037.5, 1052.5, 220, 24, color=INK, size=cap(15), font=WD, align="center",
             text="TIMEOUTS: {n}"),
        text(f"{side}Bonus", 737.5, 1037.5, 1052.5, 150, 24, color="#ecd41a", size=cap(15), font=WD, align="center",
             text="BONUS"),
    ]

bug = {
    "width": 1697, "height": 130,
    # 1697 of the frame's 1920 px, its foot 1057.5 of 1084 (26.5 up);
    # centered (its middle at 960.5).
    "span": round(1697 / 1920, 4), "bottom": round(26.5 / 1084, 4), "place": "center",
    "image": data("fox-plate.webp", "image/webp"),
    "shadow": "none", "font": WD,
    "fonts": [{"name": N, "src": data("fonts/Saira-Name-Bold.woff2", "font/woff2")},
              {"name": WD, "src": data("fonts/Saira-Wide-ExtraBold.woff2", "font/woff2")},
              {"name": SC, "src": data("fonts/Saira-Score-ExtraBold.woff2", "font/woff2")}],
    "timeouts": 4,
    "pieces": pieces,
}
net = {
    "network": "FOX",
    "scoreBug": bug,
}
json.dump(net, open(OUT, 'w'), separators=(',', ':'))
print(OUT, os.path.getsize(OUT))
