# The March Madness bug (2025 and 2026 tournaments): one look on all four
# networks, only the network's mark in its box at the left changing (Alex,
# 12-07: "it just replaces the logo with the network but uses the same score
# bug across all"). From Alex's frames (project files college/score-bugs/
# refs/): BYU vs Wisconsin, 2nd round (CBS), a clean frame, for where
# everything is across the bar, the CBS end and the two-line round; UMBC vs
# Howard, First Four (truTV), sharper but a photo of a TV (a touch rotated,
# in perspective), for the lettering's sizes and the panels' details. Units:
# the BYU frame's px x 1.6 from the bar's left end - the bar 1161 x 54. No
# plate: every part a box. The marks are the networks' logos from
# Wikimedia Commons in white (truTV's TV cut out of its dot), as the bar
# carries them.
#
# Writes networks/mm-cbs.json, mm-tbs.json, mm-tnt.json, mm-trutv.json:
# national tournament only, 2025 on (the look of the season the game calls
# 2025, the 2024-25 one, and after).
import base64, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
NETS = os.path.join(HERE, '..', '..', 'networks')
INLINE = '--inline' in sys.argv
ART = os.path.join(NETS, 'art')
BASE = 'https://raw.githubusercontent.com/achum5/bbgmhistoric/main/college/networks/art/'

def data(path, kind):
    raw = open(os.path.join(HERE, path), 'rb').read()
    if INLINE:
        return f"data:{kind};base64," + base64.b64encode(raw).decode()
    os.makedirs(ART, exist_ok=True)
    name = os.path.basename(path)
    open(os.path.join(ART, name), 'wb').write(raw)
    return BASE + name

W, H = 1161, 54
M, S = "Roboto Condensed Medium", "Roboto Condensed SemiBold"
INK = "#ffffff"
# (Roboto's capitals are 0.711 of its size.)
cap = lambda u: round(u / 0.711, 2)

def P(show, x, y, w, h, **kw):
    return {"show": show, "x": round(x, 2), "y": round(y, 2), "w": round(w, 2), "h": round(h, 2), **kw}

def T(show, left, right, cap_top, cap_bottom, h, **kw):
    # Lettering whose capitals stand from cap_top to cap_bottom, in a box
    # from left to right, centered on them.
    mid = (cap_top + cap_bottom) / 2
    return P(show, left, mid - h / 2, right - left, h, **kw)

# The dark of the network's box and the clock's end: lit at the top, black
# at the foot.
DARK = "linear-gradient(180deg, #3c3c3f, #252628 30%, #0a0a0b 80%, #030303)"
# The score's box, light gray going a shade darker down.
LIGHT = "linear-gradient(180deg, #fdfdfd, #e9eaea 45%, #cdcfce)"

# Across the bar (units): the network's box, then each side's logo box,
# panel and score box (home's = away's 345.6 over), then the clock's end,
# split for the period, the clock, the shot clock and the round.
NET = (0, 59.2)
SHIFT = 345.6
LOGO, PANEL, SCORE = (60, 124), (124, 348), (348.8, 403.2)
END = (748.8, W)
SEP = (814.5, 902, 940)

def bug(mark, mark_w, mark_h):
    pieces = [
        P("box", NET[0], 0, NET[1] - NET[0], H, background=DARK),
        P("image", (NET[0] + NET[1]) / 2 - mark_w / 2, 28 - mark_h / 2, mark_w, mark_h,
          image=mark, fit="contain", opacity=0.9),
        P("box", END[0], 0, END[1] - END[0], H, background=DARK),
    ]
    # The thin light rules between the period, clock, shot clock and round,
    # a dark line beside each.
    for x in SEP:
        pieces += [
            P("box", x - 1.1, 0, 1.1, H, background="rgba(255,255,255,.42)"),
            P("box", x, 0, 1.1, H, background="rgba(0,0,0,.55)"),
        ]
    for side, dx in (("away", 0), ("home", SHIFT)):
        def x(v):
            return v + dx
        pieces += [
            # The logo's box in the school's color, the panel the same, a dark
            # rule between; a darker tile under the seed.
            P("box", x(LOGO[0]), 0, LOGO[1] - LOGO[0], H, background=f"{side}0"),
            P("box", x(PANEL[0]), 0, PANEL[1] - PANEL[0], H,
              background=f"linear-gradient(180deg, rgba(255,255,255,.05), rgba(0,0,0,0) 30%, rgba(0,0,0,.07)), {side}0"),
            P("box", x(PANEL[0]) - 1, 0, 2, H, background="rgba(0,0,0,.33)"),
            P(f"{side}Logo", x((LOGO[0] + LOGO[1]) / 2 - 28), 5, 56, 44),
            # The timeouts: white bars on a dark track across the panel.
            P("box", x(PANEL[0]) + 1, 28.6, PANEL[1] - PANEL[0] - 1, 5.4, background="rgba(0,0,0,.5)"),
            P(f"{side}Timeouts", x(129.5), 30.6, 211, 2.5, color=INK, off="rgba(255,255,255,0)", spacing=5.6),
            # The seed on a darker tile as wide as it (to the track), the name
            # at its own place after it.
            P(f"{side}Region", x(PANEL[0]), 0, 40, 28.6, color=INK, size=cap(14.7), font=M,
              align="left", text="{poll}", sub=cap(14.7), subRaise=0.8,
              background="rgba(0,0,0,.16)", hug=[6.6, 2.6], proportional=True),
            T(f"{side}Region", x(155.2), x(342), 3.7, 22.7, 34, color=INK, size=cap(18.6), font=M,
              align="left", upper=True, text="{region}", letters=14, spacing=-0.25),
            T(f"{side}Fouls", x(131.7), x(250), 38.9, 51.3, 22, color=INK, size=cap(12), font=M,
              align="left", upper=True, text="FOULS:{n}", spacing=-0.2),
            T(f"{side}Ball", x(290), x(343), 38.9, 51.3, 22, color=INK, size=cap(12), font=M,
              align="right", text="POSS", spacing=-0.6),
            # The score's box, a dark gap round it.
            P("box", x(SCORE[0]) - 0.8, 0, SCORE[1] - SCORE[0] + 0.8, H, background="rgba(0,0,0,.6)"),
            P("box", x(SCORE[0]), 0, SCORE[1] - SCORE[0], H, background=LIGHT),
            T(f"{side}Score", x(SCORE[0]), x(SCORE[1]), 9.8, 42.2, 50, color="#1d1d1e", size=cap(32.4),
              font=S, align="center"),
        ]
    # (Away's score box to home's logo box: a black gap.)
    pieces.insert(3, P("box", SCORE[1], 0, SHIFT + LOGO[0] - SCORE[1], H, background="#050505"))
    pieces += [
        T("period", END[0], SEP[0], 17.2, 39.4, 40, color=INK, size=cap(22.2), font=M, align="center",
          ordinal="small", sub=cap(16.2), upper=True),
        T("clock", SEP[0], SEP[1], 16.9, 39.5, 40, color=INK, size=cap(22.6), font=M, align="center"),
        T("shotClock", SEP[1], SEP[2], 19.2, 40.1, 40, color=INK, size=cap(20.9), font=M, align="center"),
        # The round: one line, or two ("NCAA EAST / 2ND ROUND") when long -
        # smaller and lifted (BYU vs Wisconsin's).
        T("series", SEP[2] + 4, W - 6, 21.4, 37.7, 40, color=INK, size=cap(16.3), font=S, align="center",
          upper=True, letters=17, lines=2, sub=cap(12.9), subRaise=3.6, ordinal="small"),
    ]
    return {
        "width": W, "height": H,
        # Centered, up off the foot (the BYU vs Wisconsin frame: 726 of its
        # 832 px, its foot 13 px up).
        "span": 0.8726, "bottom": 0.0156, "place": "center",
        "shadow": "none", "font": S,
        "fonts": [{"name": M, "src": data("fonts/RobotoCondensed-Medium.woff2", "font/woff2")},
                  {"name": S, "src": data("fonts/RobotoCondensed-SemiBold.woff2", "font/woff2")}],
        "timeouts": 4,
        "pieces": pieces,
    }

for slug, name, logo, mw, mh in (
    ("cbs", "CBS", "cbs-logo.png", 42, 42),
    ("tbs", "TBS", "tbs-logo.png", 48, 25.8),
    ("tnt", "TNT", "tnt-logo.png", 41, 41),
    ("trutv", "truTV", "trutv-logo.png", 52, 20),
):
    net = {
        "network": name,
        "logo": data(logo, "image/png"),
        "tourneys": ["national"],
        "from": 2025,
        "scoreBug": bug(data(f"mm-{slug}-mark.png", "image/png"), mw, mh),
    }
    out = os.path.join(NETS, f"mm-{slug}.json")
    json.dump(net, open(out, 'w'), separators=(',', ':'))
    print(out, os.path.getsize(out))
