# WHAT EACH TEAM'S OWN BROADCAST PUTS UP IN THE BUILDING before a game: the
# strap under a man warming up (`name`: him, what he has done lately, one thing
# more), the look of its boards (`cards`) and, where it had none, its matchup
# bar - each off its own opening, watched 12-28 (project files
# threads/lead-ins-1228/watched.md). Run after locals.py: added to its files.
from olib import *

INFO = json.load(open(f"{BB}/team-info.json"))
bug = lambda t: INFO[t]["seasons"]["2026"]["scoreBug"]
BLK, WIDE = woff("LO Block", "Archivo:wdth,wght@125,900"), woff("LO Wide", "Archivo:wdth,wght@112,800")
COND, CONDM = woff("LO Cond", "Barlow Condensed:wght@700"), woff("LO Cond Medium", "Barlow Condensed:wght@500")
HUM, HUMS = woff("LO Sans Bold", "Open Sans:wght@700"), woff("LO Sans Semi", "Open Sans:wght@600")
HUMX = woff("LO Sans Heavy", "Open Sans:wght@800")


def own(t, name):
    """A font of the team's own bug."""
    return next(f for f in bug(t)["fonts"] if f["name"] == name)


M = {"side": "away", "slot": 0}
UP = {"upper": True}
grow = lambda t=0, ms=380: late(t, t + ms, {"scaleX": 0}) | {"origin": "0% 50%"}
drop = lambda t=0, ms=300: late(t, t + ms, {"scaleY": 0}) | {"origin": "50% 0%"}
box = lambda x, y, w, h, bg, t=0, how=grow, **k: P("box", x, y, w, h, background=bg, in_=how(t), **k)
say = lambda text, x, y, w, h, size, font, t=300, color="#fff", align="left", squeeze=.55, **k: txt(text, x, y, w, h, size, font, color=color, align=align, squeeze=squeeze, in_=fade(t, 240), **{**M, **k})
logo = lambda x, y, w, h, t=160, **k: P("logo", x, y, w, h, in_=late(t, t + 380, {"scale": .5, "opacity": 0}), **{"side": "away", **k})
LATE, NOTE = "{lately}", "{more}"


def strap(w, h, span, pieces, fonts, **k):
    return {"width": w, "height": h, "span": span, "place": "left", "bottom": .075, "font": fonts[0]["name"], "fonts": fonts, **k, "pieces": pieces, "out": gone(0, 260, x=-60)}


def cells(x, y, w, h, n, vf, vs, lf, ls, t=420, gap=0, bg=None, color="#fff", dim="#c9ccd2", top=False, first=None, **k):
    """A figure to a cell, its word under it (`top`: over it)."""
    out = []
    for i in range(n):
        at, there = x + i * (w + gap), {"needs": "{fig%d}" % i, **M}
        if bg:
            out.append(box(at, y, w, h, first if first and i == 0 else bg, t - 160 + i * 60, drop, **there))
        a, b = (y + h * .32, h * .66) if top else (y + h * .04, h * .62)
        out.append(say("{fig%d}" % i, at + 6, a, w - 12, b, vs, vf, t + i * 60, color, "center", **k))
        a, b = (y + h * .05, h * .3) if top else (y + h * .64, h * .3)
        out.append(say("{of%d}" % i, at + 6, a, w - 12, b, ls, lf, t + i * 60, dim, "center", upper=True, needs="{fig%d}" % i))
    return out


NAME, CARDS, BAR = {}, {}, {}

# ---- The house most of the league's own come from: a thin band of dark silver
# that opens into his logo, his number, him and a cell to a figure, a tab over
# it (what they are of), one under it in gold.
GC = own("CHO", "Gothic Condensed Wide")
G = GC["name"]
SILVER = "linear-gradient(180deg, #f6f7f8 0%, #cfd2d5 50%, #a9adb1 100%)"
DARK = "linear-gradient(180deg, #2b2d30 0%, #121315 45%, #060607 100%)"
house = strap(1180, 200, .6, [
    box(196, 0, 520, 46, "linear-gradient(180deg, #3b3e42, #17181a)", 420, drop, clip="polygon(0 0, 97% 0, 100% 100%, 0 100%)", needs=LATE, **M),
    say(LATE, 214, 2, 480, 44, 32, G, 520, "#e9ebed", **UP),
    box(0, 44, 1180, 108, "linear-gradient(180deg, #8d9195, #4a4d50 50%, #2a2c2e)", 0),
    box(110, 50, 86, 96, "linear-gradient(180deg, color-mix(in srgb, away0 82%, #fff), away0 45%, color-mix(in srgb, away0 70%, #000))", 160),
    say("{number}", 112, 50, 82, 96, 62, G, 320, "awayInk", "center"),
    box(196, 50, 978, 96, DARK, 160),
    box(4, 48, 106, 100, SILVER, 60), logo(10, 50, 94, 96),
    say("{first}", 214, 54, 330, 34, 32, G, 340, "#c9ccd0", **UP),
    say("{last}", 214, 86, 330, 56, 56, G, 380, **UP),
    *cells(560, 50, 150, 96, 4, G, 58, G, 28, 440, 3, "rgba(255,255,255,.07)"),
    box(196, 152, 700, 46, "linear-gradient(180deg, #1c1d1f, #0a0a0b)", 640, drop, needs=NOTE, **M),
    say(NOTE, 214, 152, 664, 46, 33, G, 760, "#f3c64a", **UP),
], [GC])
for t in ("CHO", "IND", "MIL"):
    NAME[t] = house
# (Capped in silver at both ends, black between: San Antonio's, Oklahoma City's.)
capped = strap(1180, 176, .6, [
    box(560, 0, 610, 44, "#0b0c0d", 420, drop, needs=LATE, **M), say(LATE, 580, 0, 570, 44, 31, G, 520, "#d9dcdf", **UP),
    box(0, 44, 1180, 100, "linear-gradient(180deg, #232527, #0b0c0d 60%, #000)", 0, radius=10, border="4px solid #b9bdc1"),
    box(4, 48, 108, 92, SILVER, 80, radius=8), box(1150, 48, 26, 92, SILVER, 300, radius=8), logo(12, 49, 92, 90),
    say("{number}", 118, 48, 80, 92, 56, G, 300, "#c3c7cb", "center"), box(200, 58, 3, 72, "#5b5f63", 300, drop),
    say("{first}", 218, 52, 330, 32, 31, G, 340, "#b9bdc1", **UP), say("{last}", 218, 82, 330, 54, 54, G, 380, **UP),
    *cells(560, 48, 146, 92, 4, G, 55, G, 27, 440), box(218, 140, 600, 40, "#0b0c0d", 640, drop, needs=NOTE, **M), say(NOTE, 232, 138, 572, 40, 31, G, 760, "#e6e8ea", **UP),
], [GC])
NAME["SAS"] = NAME["OKC"] = capped
# (A black square with the mark and his number, him on white, black under it.)
square = strap(900, 210, .47, [
    box(0, 0, 210, 210, "linear-gradient(180deg, #26282b, #060607)", 0), logo(14, 14, 124, 124), box(148, 14, 3, 182, "away0", 200, drop),
    say("{number}", 14, 140, 124, 62, 56, G, 320, "#fff", "center"),
    box(151, 0, 749, 112, "linear-gradient(180deg, #ffffff, #dfe2e5)", 120),
    say("{first}", 172, 6, 700, 38, 37, G, 320, "#33373b", **UP), say("{last}", 172, 42, 700, 66, 68, G, 360, "#0b0c0e", **UP),
    box(151, 112, 749, 98, "linear-gradient(180deg, #1b1d20, #08090a)", 300),
    say(LATE + ": {figs}", 172, 114, 708, 48, 37, G, 480, squeeze=.5, **UP), say(NOTE, 172, 160, 708, 44, 33, G, 560, "#f3c64a", **UP),
], [GC])
for t in ("LAC", "MEM", "MIN"):
    NAME[t] = square
# (Orlando's: a small box of glass.)
NAME["ORL"] = strap(820, 200, .44, [
    box(0, 0, 820, 200, "linear-gradient(135deg, rgba(214,226,238,.94), rgba(150,172,196,.92))", 0, border="3px solid #ffffff"),
    box(0, 0, 190, 200, "linear-gradient(180deg, away0, color-mix(in srgb, away0 60%, #000))", 80), logo(14, 20, 162, 160),
    say("{first} {last}", 210, 10, 590, 62, 58, G, 320, "#0b1c33", **UP), box(210, 74, 590, 3, "away0", 360),
    say("{figs}", 210, 80, 590, 56, 46, G, 440, "#0b1c33", squeeze=.5, **UP), say(LATE, 210, 138, 590, 46, 34, G, 520, "#2d4668", **UP),
], [GC])
# (Miami's: its mark on a torn brush of red, the rest straight on the picture.)
SH = "0 3px 8px rgba(0,0,0,.9), 0 0 3px rgba(0,0,0,.8)"
TORN = "polygon(0 8%, 9% 2%, 22% 6%, 38% 0, 55% 5%, 71% 1%, 92% 7%, 97% 18%, 91% 31%, 100% 44%, 93% 57%, 98% 71%, 90% 84%, 95% 95%, 70% 92%, 54% 100%, 33% 94%, 16% 99%, 3% 93%, 6% 74%, 0 58%, 5% 40%, 1% 24%)"
NAME["MIA"] = strap(1000, 220, .54, [
    P("box", 0, 0, 220, 220, background="linear-gradient(160deg, color-mix(in srgb, away0 88%, #fff), away0 45%, color-mix(in srgb, away0 60%, #000))", clip=TORN, in_=late(0, 340, {"scale": .3, "turn": -14, "opacity": 0})), logo(34, 30, 152, 160),
    say("{first} {last}", 246, 4, 740, 74, 72, G, 280, shadow=SH, **UP), say("{figs}", 246, 78, 740, 66, 58, G, 380, "#ffd36a", shadow=SH, squeeze=.5, **UP),
    say(LATE, 246, 142, 740, 40, 35, G, 460, shadow=SH, **UP), say(NOTE, 246, 180, 740, 40, 35, G, 540, shadow=SH, **UP),
], [GC])

# ---- NBC Sports' four: him small, then big, on a slanted plate of the team's
# color (Boston, Philadelphia); all across the foot of the picture
# (Sacramento, the Bay).
AB, ABB = own("BOS", "Archivo Expanded Black"), own("BOS", "Barlow Semi Condensed Bold L")
A, B = AB["name"], ABB["name"]
NAME["BOS"] = NAME["PHI"] = strap(1000, 236, .52, [
    box(0, 0, 1000, 152, "linear-gradient(180deg, color-mix(in srgb, away0 88%, #fff), away0 40%, color-mix(in srgb, away0 62%, #000))", 0, clip="polygon(0 0, 100% 0, 95.4% 100%, 0 100%)"),
    box(0, 0, 164, 152, "linear-gradient(180deg, #fff, #d5d8dc)", 80, clip="polygon(0 0, 100% 0, 71% 100%, 0 100%)"), logo(2, 14, 124, 124),
    say("{first}", 184, 12, 760, 42, 38, B, 320, "awayInk", spacing=6, **UP), say("{last}", 176, 52, 760, 90, 88, A, 360, "awayInk", italic=True, **UP),
    box(0, 156, 958, 80, "linear-gradient(180deg, #2a2c30, #0f1012)", 260, clip="polygon(0 0, 100% 0, 97.4% 100%, 0 100%)"),
    say(LATE + ": |{figs}", 24, 158, 900, 42, 34, B, 460, "#b8bcc2", sub=38, subFont=B, subColor="#ffffff", squeeze=.5, **UP), say(NOTE, 24, 198, 900, 36, 31, B, 560, "#e9c46a", **UP),
], [AB, ABB])
NAME["SAC"] = strap(1800, 190, .94, [
    box(0, 0, 1800, 176, "linear-gradient(180deg, color-mix(in srgb, away0 85%, #fff), away0 35%, color-mix(in srgb, away0 55%, #000))", 0),
    box(0, 176, 1800, 8, "#e6e8eb", 160), box(0, 0, 200, 176, "linear-gradient(180deg, #f7f8f9, #c7cbd1)", 60), logo(20, 10, 160, 156),
    say("{first} {last}", 228, 8, 1300, 86, 78, A, 320, "awayInk", **UP),
    say(LATE + ": |{figs}", 228, 92, 1300, 46, 43, B, 440, "awayInk", sub=46, subFont=B, subColor="#ffffff", squeeze=.5, **UP), say(NOTE, 228, 136, 1300, 36, 34, B, 540, "awayInk", **UP),
], [AB, ABB], place="center", bottom=.05)
NAME["GSW"] = strap(1800, 190, .94, [
    box(120, 0, 640, 48, "#050607", 340, drop, needs=LATE, **M), say(LATE, 144, 0, 600, 48, 35, B, 460, **UP),
    box(0, 48, 1800, 142, "linear-gradient(180deg, rgba(38,41,46,.97), rgba(12,13,15,.97))", 0), box(0, 48, 1800, 5, "away1", 120),
    logo(24, 60, 122, 120), say("{first} {last}", 176, 56, 1340, 74, 68, A, 340), say("{figs}", 176, 126, 860, 56, 45, B, 440, "#d6d9dd"), say(NOTE, 1050, 126, 480, 56, 38, B, 560, "away1", "right"),
], [AB, ABB], place="center", bottom=.05)

# ---- New York's: a square of the team's second color, his number in a ring.
NA, NB = own("NYK", "Asap Condensed Black"), own("NYK", "Archivo ExtraCondensed Black")
a, b = NA["name"], NB["name"]
NAME["NYK"] = strap(940, 214, .5, [
    box(0, 0, 152, 146, "away1", 0), logo(12, 10, 128, 126), box(152, 0, 788, 146, "linear-gradient(180deg, away0, color-mix(in srgb, away0 78%, #000))", 80),
    P("box", 172, 26, 94, 94, radius=99, border="5px solid #fff", in_=late(280, 560, {"scale": .3, "opacity": 0})), say("{number}", 176, 26, 86, 94, 54, a, 380, "#fff", "center"),
    say("{first}", 288, 10, 632, 46, 42, a, 340, **UP), say("{last}", 288, 52, 632, 88, 88, a, 380, **UP),
    box(0, 146, 940, 68, "#ffffff", 260), say(LATE + " |{figs}", 20, 146, 900, 68, 38, a, 480, "away0", sub=40, subFont=a, subColor="#111214", squeeze=.45, **UP, needs="{figs}"),
], [NA])
# ---- Chicago's: right along the foot, the mark taller than it.
TB, TM, TS = own("CHI", "Tomorrow Bold"), own("CHI", "Tomorrow Medium"), own("CHI", "Big Shoulders Bold")
NAME["CHI"] = strap(1800, 214, .94, [
    box(250, 0, 560, 50, "#0b0506", 380, drop, clip="polygon(0 0, 100% 0, 96% 100%, 0 100%)", needs=LATE, **M), say(LATE, 274, 0, 500, 50, 36, "Tomorrow Medium", 500, **UP),
    box(0, 50, 1800, 124, "linear-gradient(90deg, color-mix(in srgb, away0 70%, #000), color-mix(in srgb, away0 45%, #000) 55%, #14060a)", 0), box(0, 50, 1800, 5, "away0", 140),
    logo(20, 6, 206, 200), box(250, 62, 96, 100, "#0b0506", 260, drop), say("{number}", 252, 62, 92, 100, 58, "Tomorrow Bold", 340, "#fff", "center"),
    say("{first}", 366, 58, 480, 44, 40, "Tomorrow Medium", 340, **UP), say("{last}", 366, 98, 480, 72, 70, "Tomorrow Bold", 380, **UP),
    *cells(870, 56, 164, 116, 4, "Tomorrow Bold", 62, "Tomorrow Medium", 32, 460, 4, "rgba(0,0,0,.32)"),
    box(866, 174, 680, 42, "#0b0506", 640, drop, needs=NOTE, **M), say(NOTE, 884, 174, 644, 42, 32, "Tomorrow Medium", 740, "#f0c14b", **UP),
], [TB, TM], place="center", bottom=.045)
# ---- Phoenix's: a dark slanted plate, orange along its edges.
PA, PI = own("PHO", "Arimo Bold Narrow"), own("PHO", "Arimo Bold Italic")
SL = "polygon(3.4% 0, 100% 0, 96.6% 100%, 0 100%)"
NAME["PHO"] = strap(1020, 190, .54, [
    box(0, 0, 1020, 190, "linear-gradient(90deg, away1, color-mix(in srgb, away1 60%, #fff) 50%, away1)", 0, clip=SL), box(6, 7, 1008, 176, "linear-gradient(180deg, #2a2140, #0d0918)", 60, clip=SL),
    logo(44, 18, 156, 154), say("{first} |{last}", 222, 12, 760, 72, 60, PA["name"], 320, "#e8e3f4", sub=66, subFont=PA["name"], subColor="#ffffff", **UP),
    say(LATE + ": |{figs}", 222, 84, 740, 50, 37, PA["name"], 440, "#f0a062", sub=42, subFont=PA["name"], subColor="#ffffff", squeeze=.5, **UP), say(NOTE, 222, 132, 740, 44, 35, PI["name"], 540, "#cfc6e6", **UP),
], [PA, PI], place="center")
# ---- New Orleans': his name on black, a white cell to a figure, the one that
# counts on navy.
NBX, NAL = own("NOP", "Barlow Condensed ExtraBold"), own("NOP", "Alumni Sans Bold")
n = NBX["name"]
NAME["NOP"] = strap(960, 256, .5, [
    box(0, 0, 190, 200, "linear-gradient(180deg, away0, color-mix(in srgb, away0 70%, #000))", 0), logo(12, 16, 166, 168),
    box(190, 0, 770, 84, "#0b0c10", 80), say("{number} |{first} {last}", 212, 2, 730, 82, 58, n, 320, "away1", sub=62, subFont=n, subColor="#ffffff", **UP),
    *cells(190, 84, 190, 116, 4, n, 72, n, 34, 420, 3.3, "#ffffff", "away0", "#4a5160", first="#ffffff"),
    box(0, 200, 960, 56, "away1", 380), say(LATE, 18, 200, 460, 56, 38, n, 520, "away1Ink", **UP), say(NOTE, 480, 200, 464, 56, 36, n, 600, "away1Ink", "right", **UP),
], [NBX])
# ---- Denver's: small, in the middle.
DA, DC = own("DEN", "Archivo Condensed Heavy"), own("DEN", "Mona Sans Condensed Medium")
NAME["DEN"] = strap(980, 176, .5, [
    box(0, 0, 980, 110, "linear-gradient(180deg, color-mix(in srgb, away0 88%, #fff), away0)", 0, clip="polygon(0 0, 100% 0, 98% 100%, 0 100%)"), box(0, 0, 168, 110, "color-mix(in srgb, away0 60%, #000)", 60, clip="polygon(0 0, 100% 0, 86% 100%, 0 100%)"), logo(18, 4, 112, 102),
    say("{number}", 176, 6, 96, 98, 72, DA["name"], 300, "away1", "center"), box(280, 18, 4, 74, "away1", 320, drop),
    say("{first}", 302, 8, 640, 40, 38, DC["name"], 340, "awayInk", **UP), say("{last}", 302, 42, 640, 66, 68, DA["name"], 380, "awayInk", **UP),
    box(0, 110, 962, 66, "rgba(8,14,28,.94)", 240, clip="polygon(0 0, 100% 0, 98.8% 100%, 0 100%)"), say(LATE + " |{figs}", 22, 110, 910, 66, 34, DC["name"], 460, "#f2c65a", sub=39, subFont=DA["name"], subColor="#ffffff", squeeze=.45, **UP),
], [DA, DC], place="center")
# ---- The Lakers': his name black on white, his figures big on the team's
# color, one line in gold.
NAME["LAL"] = strap(920, 330, .46, [
    box(0, 0, 200, 272, "#ffffff", 0), logo(16, 50, 168, 172), box(200, 0, 720, 88, "#ffffff", 80), say("{first} {last}", 220, 2, 680, 84, 66, "LO Sans Heavy", 320, "#0c0c0e", **UP),
    box(200, 88, 720, 184, "linear-gradient(180deg, away0, color-mix(in srgb, away0 72%, #000))", 200, drop), say(LATE, 222, 94, 676, 46, 35, "LO Sans Semi", 420, "awayInk", **UP),
    *cells(208, 136, 176, 132, 4, "LO Sans Heavy", 68, "LO Sans Bold", 31, 480, color="awayInk", dim="awayInk"),
    box(0, 272, 920, 58, "color-mix(in srgb, away0 45%, #000)", 420, drop, needs=NOTE, **M), say(NOTE, 22, 272, 876, 56, 36, "LO Sans Bold", 640, "#fdb927", **UP),
], [HUMX, HUM, HUMS])
# ---- Utah's: a range of cut mountains behind him, a pill under.
UM, UN = own("UTA", "Mona Sans Condensed Black"), own("UTA", "Archivo Narrow Heavy")
RANGE = ["polygon(0 100%, 0 62%, 9% 34%, 15% 52%, 25% 8%, 33% 44%, 41% 22%, 52% 58%, 63% 30%, 72% 60%, 84% 42%, 100% 100%)", "polygon(0 100%, 0 80%, 12% 56%, 21% 74%, 34% 40%, 45% 70%, 58% 48%, 70% 78%, 81% 62%, 96% 100%)"]
NAME["UTA"] = strap(1000, 280, .52, [
    P("box", 0, 0, 1000, 204, background="linear-gradient(180deg, color-mix(in srgb, away0 62%, #fff), away0)", clip=RANGE[0], in_=late(0, 520, {"y": 160, "opacity": 0})),
    P("box", 0, 30, 1000, 174, background="linear-gradient(180deg, away0, color-mix(in srgb, away0 55%, #000))", clip=RANGE[1], in_=late(100, 620, {"y": 160, "opacity": 0})),
    box(0, 176, 940, 30, "color-mix(in srgb, away0 55%, #000)", 0), logo(10, 40, 164, 160), say("{first} {last}", 192, 98, 740, 92, 82, UM["name"], 420, shadow=SH),
    box(0, 212, 960, 66, "linear-gradient(180deg, color-mix(in srgb, away0 80%, #fff), away0)", 360, radius=33), say(LATE + ": |{figs}", 30, 212, 900, 66, 37, UN["name"], 560, "awayInk", sub=40, subFont=UN["name"], subColor="awayInk", squeeze=.45),
], [UM, UN])
# ---- Houston's fact strip.
HA, HS = own("HOU", "Archivo SemiCondensed Black"), own("HOU", "Fira Sans Condensed Bold")
CHROME = "linear-gradient(180deg, #f1f3f5, #8f959c 48%, #5a6067 52%, #c9ced4)"
NAME["HOU"] = strap(1160, 214, .6, [
    box(150, 0, 640, 54, "linear-gradient(180deg, #3c4148, #1c1f23)", 340, drop, clip="polygon(0 0, 97% 0, 100% 100%, 0 100%)"), say("{first} {last}", 172, 0, 590, 54, 42, HA["name"], 420, **UP),
    box(0, 54, 1160, 106, CHROME, 0, clip="polygon(0 0, 100% 0, 97% 100%, 0 100%)"), box(150, 60, 1000, 94, "linear-gradient(180deg, away0, color-mix(in srgb, away0 60%, #000))", 160, clip="polygon(0 0, 100% 0, 97% 100%, 0 100%)"),
    logo(12, 56, 126, 102), say("{figs}", 176, 60, 930, 94, 62, HA["name"], 420, "awayInk", squeeze=.5, **UP),
    box(150, 160, 940, 52, "#17191c", 400, drop), say(LATE + " |{more}", 172, 160, 896, 52, 35, HS["name"], 560, "#c5cad1", sub=36, subFont=HS["name"], subColor="#ffcf57", squeeze=.5, **UP),
], [HA, HS])
# ---- Toronto's: black over the team's color, a line of white along the top.
TO, TE = own("TOR", "Mona Sans Bold"), own("TOR", "Archivo Expanded Bold")
NAME["TOR"] = strap(1000, 216, .53, [
    box(0, 0, 1000, 44, "#f4f4f4", 220, drop), say(LATE, 20, 0, 900, 44, 32, TO["name"], 420, "#141416", **UP),
    box(0, 44, 1000, 172, "linear-gradient(180deg, #1d1e21, #0a0a0b)", 0), box(0, 44, 190, 172, "away0", 80), logo(18, 56, 154, 148),
    say("{first} |{last}", 212, 52, 766, 70, 50, TO["name"], 340, "#c8cace", sub=58, subFont=TE["name"], subColor="#ffffff", **UP), box(212, 124, 766, 3, "away0", 380),
    say("{figs}", 212, 126, 766, 48, 42, TO["name"], 460, squeeze=.5, **UP), say(NOTE, 212, 172, 766, 40, 33, TO["name"], 560, "#c8cace", **UP),
], [TO, TE])
# ---- Washington's flat blocks.
WB, WD = own("WAS", "Barlow Condensed ExtraBold"), own("WAS", "DM Sans ExtraBold")
NAME["WAS"] = strap(980, 220, .52, [
    box(0, 0, 212, 220, "#ffffff", 0), logo(18, 20, 176, 180), box(212, 0, 768, 132, "away0", 80), say("{last}", 234, 4, 726, 128, 122, WB["name"], 340, "awayInk", squeeze=.5, **UP),
    box(212, 132, 768, 88, "#0d1c40", 220), say("{first} · " + LATE, 234, 134, 726, 40, 34, WB["name"], 440, "#c6d0e6", **UP), say("{figs}", 234, 172, 726, 46, 42, WB["name"], 520, squeeze=.5, **UP),
], [WB])
# ---- Detroit's pill.
DM = own("DET", "Mona Sans ExtraBold")
DH = own("DET", "Hanken Grotesk Bold")
NAME["DET"] = strap(1040, 170, .55, [
    box(0, 0, 1040, 170, "linear-gradient(90deg, #ffffff 0 17%, #0b1c3f 17.1%, #12295a 70%, away0)", 0, radius=85, border="5px solid #ffffff"), logo(34, 20, 134, 130),
    say("{first} {last}", 204, 12, 790, 66, 58, DM["name"], 320), say("{figs}", 204, 74, 790, 48, 41, DM["name"], 420, "#ffffff", squeeze=.5), say(LATE + " |{more}", 204, 120, 760, 38, 31, DH["name"], 520, "#a9c0ee", sub=31, subFont=DH["name"], subColor="#ffffff", squeeze=.5),
], [DM, DH])
# ---- Cleveland's: wine, edged in gold.
CI, CC = CARD_CLE = bug("CLE")["leadIn"]["cards"]["fonts"][:2]
GOLD = "linear-gradient(90deg, #8f6a35, #f3dfae 30%, #b8905a 60%, #f6e6bd)"
NAME["CLE"] = strap(1040, 204, .55, [
    box(0, 0, 1040, 204, GOLD, 0), box(5, 5, 1030, 194, "linear-gradient(100deg, color-mix(in srgb, away0 92%, #fff), color-mix(in srgb, away0 60%, #000) 55%, color-mix(in srgb, away0 40%, #000))", 60), box(190, 5, 4, 194, GOLD, 240, drop), logo(18, 20, 162, 164),
    say("{first} |{last}", 214, 12, 800, 74, 52, CC["name"], 340, "#f1dfe6", sub=64, subFont=CI["name"], subColor="#ffffff", **UP), say(LATE, 214, 82, 800, 38, 32, CC["name"], 420, "#e9cf98", **UP),
    say("{figs}", 214, 116, 800, 46, 43, CI["name"], 480, squeeze=.5, **UP), say(NOTE, 214, 160, 800, 34, 30, CC["name"], 560, "#f1dfe6", **UP),
], [CI, CC])
# ---- Portland's: a badge, then a dark slanted bar: him, why he matters.
SN, BI = own("POR", "Saira Narrow Heavy Italic"), own("POR", "Barlow Condensed Bold Italic")
NAME["POR"] = strap(1080, 170, .57, [
    box(120, 0, 960, 170, "linear-gradient(180deg, #2c2e31, #0c0d0e)", 80, clip="polygon(0 0, 100% 0, 93.6% 100%, 0 100%)"), box(120, 164, 906, 6, "away0", 240),
    box(0, 0, 216, 170, "linear-gradient(180deg, away0, color-mix(in srgb, away0 70%, #000))", 0, clip="polygon(28% 0, 100% 0, 72% 100%, 0 100%)"), logo(46, 20, 126, 130),
    say("{first} {last}", 226, 8, 780, 78, 68, SN["name"], 320, **UP), say("{figs}", 214, 82, 780, 44, 42, BI["name"], 420, squeeze=.5, **UP), say(LATE + " |{more}", 206, 122, 760, 40, 34, BI["name"], 500, "#c4c8cc", sub=34, subFont=BI["name"], subColor="#ff5a62", squeeze=.5, **UP),
], [SN, BI])
# ---- Dallas's: silver on royal blue; Atlanta's: silver frame; Brooklyn's:
# black and white.
OU, OX, FG = own("DAL", "Outfit Bold"), own("DAL", "Outfit ExtraBold"), own("DAL", "Figtree Bold")
STEEL = "linear-gradient(180deg, #ffffff, #b8c0c9 46%, #8b949e 54%, #dfe4e9)"
NAME["DAL"] = strap(1020, 190, .54, [
    box(0, 0, 1020, 190, STEEL, 0, radius=8), box(6, 6, 178, 178, "linear-gradient(180deg, #0b0d12, #1b2230)", 60, radius=5), logo(20, 18, 150, 154), box(190, 6, 824, 106, "linear-gradient(180deg, color-mix(in srgb, away0 88%, #fff), away0 50%, color-mix(in srgb, away0 70%, #000))", 120, radius=5),
    say("{first} |{last}", 214, 8, 776, 102, 56, OU["name"], 320, "#dfe9f6", sub=70, subFont=OX["name"], subColor="#ffffff", **UP), box(190, 112, 824, 72, "#0b0d12", 260, radius=5),
    say(LATE + " |{figs}", 214, 112, 776, 72, 34, FG["name"], 460, "#9fb4cf", sub=39, subFont=OU["name"], subColor="#ffffff", squeeze=.45, **UP),
], [OU, OX, FG])
AC, AL = own("ATL", "Barlow Condensed ExtraBold"), own("ATL", "Alumni Sans Bold")
NAME["ATL"] = strap(1000, 214, .53, [
    box(0, 0, 1000, 214, "linear-gradient(180deg, #f3f4f5, #a9adb1 50%, #d7dadc)", 0), box(7, 7, 180, 200, "linear-gradient(180deg, color-mix(in srgb, away0 86%, #fff), color-mix(in srgb, away0 80%, #000))", 80), logo(18, 24, 158, 166),
    box(194, 7, 799, 92, "linear-gradient(180deg, #ffffff, #e6e8ea)", 120), say("{first} {last}", 214, 8, 760, 90, 76, AC["name"], 340, "#1e2230", **UP),
    box(194, 105, 799, 102, "linear-gradient(180deg, #2b3550, #182037)", 220), say(LATE + ": |{figs}", 214, 106, 760, 54, 38, AC["name"], 440, "#c5cce0", sub=43, subFont=AC["name"], subColor="#ffffff", squeeze=.5, **UP), say(NOTE, 214, 158, 760, 44, 35, AC["name"], 540, "#ffffff", **UP),
], [AC])
BN, HK = own("BRK", "Bebas Neue"), own("BRK", "Hanken Grotesk Black")
NAME["BRK"] = strap(960, 206, .5, [
    box(0, 0, 200, 206, "#ffffff", 0), logo(18, 20, 164, 166), box(200, 0, 760, 116, "#0a0a0b", 80), say("{first} {last}", 224, 6, 716, 110, 92, BN["name"], 320, **UP),
    box(200, 116, 760, 90, "#f2f2f2", 200), box(200, 112, 760, 6, "#0a63e8", 260), say("{figs}", 224, 118, 716, 50, 48, BN["name"], 440, "#0a0a0b", squeeze=.5, **UP), say(LATE, 224, 166, 716, 38, 35, BN["name"], 520, "#55585e", **UP),
], [BN])


# (The Lakers in purple, Portland in red, Washington in red on navy: as these
# broadcasts have them, whatever the color their pages lead with.)
OWN = {"LAL": ["#552583", "#fdb927", "#0c0c0e"], "POR": ["#d9262d", "#111214", "#ffffff"], "WAS": ["#e31837", "#0b2a55", "#ffffff"]}


# ---- THE BOARDS (injuries, streaks, standings, last meetings) in each one's
# own look: the ones that had none.
def board(t, head, body, paper, ink, dim, title, title_ink, edge, team, team_ink, lead, lead_ink, **k):
    fs = [f for f in dict.fromkeys((head["name"], body["name"]))]
    return {"font": head["name"], "bodyFont": body["name"], "fonts": [f for f in (head, body)][: len(fs)], "upper": True, "spacing": .01, "background": paper, "radius": 0, "shadow": "0 0.6em 2em rgba(0,0,0,.6)", "ink": ink, "dim": dim, "head": title, "headInk": title_ink, "edge": edge, "rule": "rgba(255,255,255,.12)", "team": team, "teamInk": team_ink, "lead": lead, "leadInk": lead_ink, "meter": "team0", "track": "rgba(255,255,255,.08)", "label": "transparent", "labelInk": dim, "teamColors": OWN, **k}


FLAT, DEEP = "team0", "linear-gradient(180deg, color-mix(in srgb, team0 86%, #fff), team0 45%, color-mix(in srgb, team0 72%, #000))"
CARDS |= {
    "BRK": board("BRK", BN, HK, "rgba(8,8,9,.95)", "#ffffff", "#a9acb1", "#ffffff", "#0a0a0b", "#0a63e8", "#17181a", "#ffffff", "#ffffff", "#0a0a0b", fontScale=1.16, spacing=.03),
    "CHI": board("CHI", TB, TM, "linear-gradient(120deg, rgba(74,8,24,.96), rgba(20,6,10,.96) 60%)", "#ffffff", "#e2bcc5", "#0b0506", "#ffffff", "#ce1141", "linear-gradient(90deg, team0, color-mix(in srgb, team0 60%, #000))", "teamInk", "#ffffff", "#7a0c24"),
    "DAL": board("DAL", OU, FG, "linear-gradient(180deg, rgba(16,40,82,.96), rgba(8,16,34,.96))", "#ffffff", "#a9c0dd", STEEL, "#0b1c36", STEEL, DEEP, "teamInk", "#ffffff", "#00538c", radius=.3, border=".12em solid #aeb7c1"),
    "DEN": board("DEN", DA, DC, "linear-gradient(115deg, rgba(14,34,64,.97) 0 58%, rgba(23,52,94,.97) 58.2%)", "#ffffff", "#b6c6df", "#0a1a33", "#fec524", "#fec524", FLAT, "teamInk", "#fec524", "#0e2240"),
    "DET": board("DET", DM, DH, "linear-gradient(180deg, rgba(13,31,70,.97), rgba(8,18,42,.97))", "#ffffff", "#a9c0ee", "linear-gradient(90deg, #c8102e, #1d42ba)", "#ffffff", "#ffffff", DEEP, "teamInk", "#ffffff", "#12295a", radius=.9, border=".14em solid #ffffff", upper=False),
    "GSW": board("GSW", AB, ABB, "linear-gradient(180deg, rgba(40,43,49,.96), rgba(12,13,15,.96))", "#ffffff", "#c3c7cd", "#050607", "#ffffff", "#ffc72c", DEEP, "teamInk", "#ffc72c", "#101113", fontScale=.86),
    "HOU": board("HOU", HA, HS, "linear-gradient(180deg, rgba(44,48,54,.97), rgba(16,18,21,.97))", "#ffffff", "#b9c0c8", "linear-gradient(180deg, #4b5159, #202327)", "#ffffff", CHROME, DEEP, "teamInk", "#ffffff", "#ba0c2f", border=".1em solid #9aa1a9"),
    "LAL": board("LAL", HUMX, HUMS, "rgba(6,5,9,.95)", "#ffffff", "#c7bdd6", "#ffffff", "#0c0c0e", "#552583", FLAT, "teamInk", "#fdb927", "#1b0c2c", rule="rgba(255,255,255,.4)", border=".1em solid #ffffff"),
    "NOP": board("NOP", NBX, NAL, "rgba(255,255,255,.97)", "#0c2340", "#5a6478", "#0c2340", "#ffffff", "#b4975a", FLAT, "teamInk", "#0c2340", "#ffffff", rule="rgba(12,35,64,.16)", track="rgba(12,35,64,.1)", fontScale=1.12, labelInk="#0c2340"),
    "NYK": board("NYK", NA, NB, "rgba(255,255,255,.98)", "#111214", "#5b6068", "#f58426", "#ffffff", "#006bb6", FLAT, "teamInk", "#006bb6", "#ffffff", rule="rgba(17,18,20,.16)", track="rgba(17,18,20,.09)", labelInk="#006bb6"),
    "PHI": board("PHI", AB, ABB, "linear-gradient(180deg, rgba(28,38,62,.96), rgba(11,15,27,.96))", "#ffffff", "#b5bfd4", "#ffffff", "#12305f", "#ed174c", DEEP, "teamInk", "#ffffff", "#12305f", fontScale=.86),
    "PHO": board("PHO", PA, own("PHO", "Arimo Regular"), "linear-gradient(180deg, rgba(42,30,72,.97), rgba(13,9,24,.97))", "#ffffff", "#cfc6e6", "linear-gradient(90deg, #1d1160, #3a1d78)", "#ffffff", "#e56020", DEEP, "teamInk", "#e56020", "#ffffff", radius=.3, border=".1em solid #c9ccd2"),
    "POR": board("POR", SN, BI, "linear-gradient(180deg, rgba(44,46,49,.97), rgba(12,13,14,.97))", "#ffffff", "#c4c8cc", "#0b0b0c", "#ffffff", "#e03a3e", "linear-gradient(100deg, team0 0 88%, transparent 88.2%)", "teamInk", "#e03a3e", "#ffffff"),
    "SAC": board("SAC", AB, ABB, "linear-gradient(180deg, rgba(88,80,106,.95), rgba(48,42,62,.95))", "#ffffff", "#d3cce0", "#ffffff", "#40226b", "#c4ced4", DEEP, "teamInk", "#ffffff", "#5a2d81", fontScale=.86),
    "TOR": board("TOR", TO, own("TOR", "Yantramanav Medium"), "linear-gradient(180deg, rgba(26,27,30,.97), rgba(9,9,10,.97))", "#ffffff", "#c8cace", "#ce1141", "#ffffff", "#ffffff", FLAT, "teamInk", "#ffffff", "#ce1141"),
    "UTA": board("UTA", UM, UN, "linear-gradient(180deg, rgba(64,40,112,.96), rgba(27,16,52,.96))", "#ffffff", "#d2c4ee", "#ffffff", "#3a2170", "#79a3dc", DEEP, "teamInk", "#ffffff", "#4b2a87", upper=False, radius=.5),
    "WAS": board("WAS", WB, WD, "#0d1c40", "#ffffff", "#c6d0e6", "#1b4fc4", "#ffffff", "#e31837", FLAT, "teamInk", "#ffffff", "#0d1c40", fontScale=1.12),
}

# (Boston's own, its wide letters a little smaller: long names whole.)
CARDS["BOS"] = {**bug("BOS")["leadIn"]["cards"], "fontScale": .86}

# ---- THE MATCHUP BARS they put over the city, the front of the building or
# the first look inside: the ones that had none, and those since seen.
SIDES = (("away", 0), ("home", 1))
mir = lambda W_, x, w, i: x if i == 0 else W_ - x - w
# (`side` slid in from its own end.)
come = lambda i, t=0, by=500, ms=460: late(t, t + ms, {"x": by if i else -by, "opacity": 0})
word = lambda text, x, y, w, h, size, font, t=460, color="#fff", align="center", squeeze=.55, **k: txt(text, x, y, w, h, size, font, color=color, align=align, squeeze=squeeze, in_=fade(t, 240), **k)
pop = lambda x, y, w, h, s, t=200, **k: P("logo", x, y, w, h, side=s, in_=late(t, t + 460, {"scale": .4, "opacity": 0}), **k)


def bar(w, h, span, pieces, fonts, bottom=.06, **k):
    return {"width": w, "height": h, "span": span, "place": "center", "bottom": bottom, "font": fonts[0]["name"], "fonts": fonts, **k, "pieces": pieces, "out": gone(0, 280)}


def city(t, b, over=True):
    BAR[t] = (b, over)


# Denver: the whole width, each half its team's, cut across like a stone.
w, h = 1800, 230
city("DEN", bar(w, h, .94, [p for s, i in SIDES for p in (
    box(mir(w, 0, 960, i), 0, 960, 180, f"linear-gradient({100 if i else 80}deg, color-mix(in srgb, {s}0 80%, #000), {s}0 45%, color-mix(in srgb, {s}0 84%, #fff) 45.2%, {s}0)", 0, lambda t: come(i), clip="polygon(0 0, 100% 0, 88% 100%, 0 100%)" if i == 0 else "polygon(12% 0, 100% 0, 100% 100%, 0 100%)"),
    pop(mir(w, 20, 220, i), -8, 220, 196, s, shadow="0 6px 10px rgba(0,0,0,.45)"),
    word("{region}", mir(w, 260, 520, i), 14, 520, 52, 46, DC["name"], side=s, color=f"{s}Ink", align="right" if i else "left", upper=True),
    word("{name} |{rec}", mir(w, 260, 520, i), 64, 520, 104, 88, DA["name"], side=s, color=f"{s}Ink", align="right" if i else "left", upper=True, sub=52, subFont=DC["name"], subColor=f"{s}1"),
)] + [box(0, 180, w, 50, "#081225", 300), word("{arena} | {city}, {state}", 300, 180, 1200, 50, 36, DC["name"], 620, "#f2c65a", upper=True, sub=36, subFont=DC["name"], subColor="#ffffff", spacing=2)], [DA, DC], .05))

# Detroit: one thin pill.
w, h = 1500, 168
city("DET", bar(w, h, .8, [
    box(0, 0, w, h, "linear-gradient(90deg, away0 0 24%, #0b1c3f 24.1%, #12295a 50%, #0b1c3f 75.9%, home0 76%)", 0, lambda t: late(0, 480, {"scaleX": 0}), radius=84, border="6px solid #ffffff", shadow="0 10px 26px rgba(0,0,0,.5)"),
    *[p for s, i in SIDES for p in (box(mir(w, 6, 178, i), 6, 178, 156, "#ffffff", 180, lambda t: fade(180), radius=78), pop(mir(w, 26, 138, i), 14, 138, 140, s), word("{rec}", mir(w, 190, 166, i), 0, 166, h, 50, DM["name"], side=s, color=f"{s}Ink"))],
    word("{away.name} |vs| {home.name}", 372, 22, 756, 78, 62, DM["name"], 420, sub=40, subFont=DH["name"], subColor="#a9c0ee", upper=True), word("{arena} - {city}, {state}", 372, 100, 756, 42, 30, DH["name"], 520, "#a9c0ee", upper=True),
], [DM, DH]))

# Cleveland: the network's gold between the two.
w, h = 1720, 214
city("CLE", bar(w, h, .9, [
    box(0, 44, w, 170, GOLD, 0, lambda t: late(0, 460, {"scaleX": 0})),
    *[p for s, i in SIDES for p in (
        box(5 if i == 0 else 965, 49, 750, 160, f"linear-gradient({90 if i == 0 else 270}deg, color-mix(in srgb, {s}0 90%, #fff), {s}0 40%, color-mix(in srgb, {s}0 62%, #000))", 160, lambda t: come(i, 160, 200)),
        pop(mir(w, 24, 176, i), 40, 176, 176, s, shadow="0 6px 10px rgba(0,0,0,.45)"),
        word("{region}", mir(w, 212, 524, i), 58, 524, 44, 38, CC["name"], side=s, align="right" if i else "left", color=f"{s}Ink", upper=True),
        word("{name} |{rec}", mir(w, 212, 524, i), 100, 524, 100, 72, CI["name"], side=s, align="right" if i else "left", color=f"{s}Ink", upper=True, sub=44, subFont=CC["name"], subColor=f"{s}Ink"))],
    box(760, 49, 200, 160, "linear-gradient(180deg, #3a0019, #17000a)", 200, drop), word("at", 760, 49, 200, 160, 66, CI["name"], 520, "#f1e6cd"),
    box(460, 0, 800, 44, "rgba(23,0,10,.95)", 420, drop), word("{arena} - {city}, {state}", 480, 0, 760, 44, 30, CC["name"], 600, "#f1e6cd", upper=True),
], [CI, CC]))

# Houston: three glossy boards stood on a dark stage, a ribbon under.
w, h = 1640, 420
gloss = lambda c: f"linear-gradient(180deg, color-mix(in srgb, {c} 70%, #fff) 0%, {c} 34%, color-mix(in srgb, {c} 60%, #000) 50.2%, color-mix(in srgb, {c} 82%, #000))"
city("HOU", bar(w, h, .86, [
    *[p for s, i in SIDES for p in (
        P("box", mir(w, 0, 520, i), 50, 520, 280, background=CHROME, clip="polygon(0 0, 100% 9%, 100% 91%, 0 100%)" if i == 0 else "polygon(0 9%, 100% 0, 100% 100%, 0 91%)", in_=late(80, 620, {"x": 420 if i else -420, "swing": 50 if i else -50, "opacity": 0})),
        P("box", mir(w, 8, 504, i), 60, 504, 260, background=gloss(f"{s}0"), clip="polygon(0 0, 100% 8.5%, 100% 91.5%, 0 100%)" if i == 0 else "polygon(0 8.5%, 100% 0, 100% 100%, 0 91.5%)", in_=late(80, 620, {"x": 420 if i else -420, "swing": 50 if i else -50, "opacity": 0})),
        pop(mir(w, 24, 260, i), 72, 260, 236, s, 420, shadow="0 8px 12px rgba(0,0,0,.5)"), word("{rec}", mir(w, 290, 210, i), 80, 210, 220, 74, HA["name"], 600, side=s, color=f"{s}Ink"))],
    P("box", 508, 24, 624, 330, background=CHROME, in_=late(0, 460, {"scaleY": 0})), P("box", 518, 34, 604, 310, background="linear-gradient(180deg, #4a5058 0%, #1b1e22 40%, #050607 50.2%, #1a1d21)", in_=late(60, 500, {"scaleY": 0})),
    word("{away.name} |vs| {home.name}", 538, 60, 564, 110, 74, HA["name"], 480, upper=True, sub=44, subFont=HS["name"], subColor="#c5cad1"), word("{arena}", 538, 180, 564, 70, 54, HS["name"], 560, "#ffffff", upper=True), word("{city}, {stateName}", 538, 250, 564, 58, 42, HS["name"], 620, "#c5cad1", upper=True),
    box(0, 366, w, 54, "linear-gradient(90deg, color-mix(in srgb, home0 60%, #000), home0 50%, color-mix(in srgb, home0 60%, #000))", 420, lambda t: late(420, 800, {"scaleX": 0})), word("{home.name} basketball", 100, 366, 1440, 54, 36, HA["name"], 760, "homeInk", upper=True, spacing=10),
], [HA, HS], .04))

# New Orleans: a tall panel up each side of the picture.
w, h = 1840, 900
city("NOP", bar(w, h, .97, [
    *[p for s, i in SIDES for p in (
        P("box", mir(w, 0, 430, i), 0, 430, h, background=f"linear-gradient(180deg, color-mix(in srgb, {s}0 86%, #fff), {s}0 40%, color-mix(in srgb, {s}0 66%, #000))", shadow="0 0 30px rgba(0,0,0,.5)", in_=late(0, 520, {"y": 940 if i else -940})),
        P("box", mir(w, 430, 10, i), 0, 10, h, background=f"{s}1", in_=late(120, 640, {"y": -940 if i else 940})),
        P("logo", mir(w, 0, 430, i) + 25, 60, 380, 420, side=s, shadow="0 12px 18px rgba(0,0,0,.4)", in_=late(320, 800, {"scale": 1.7, "opacity": 0})),
        word("{abbrev}", mir(w, 15, 400, i), 500, 400, 200, 200, n, 620, side=s, color=f"{s}Ink", upper=True), word("{name}", mir(w, 15, 400, i), 690, 400, 70, 62, n, 700, side=s, color=f"{s}Ink", upper=True), word("{rec}", mir(w, 15, 400, i), 764, 400, 70, 58, n, 760, side=s, color=f"{s}Ink"))],
    box(560, 770, 720, 64, "#ffffff", 520, lambda t: late(520, 860, {"scaleX": 0})), word("{arena}", 580, 770, 680, 64, 46, n, 780, "#0c2340", upper=True), box(560, 834, 720, 54, "#0c2340", 600, lambda t: late(600, 900, {"scaleX": 0})), word("{city}, {state}", 580, 834, 680, 54, 36, NAL["name"], 840, "#ffffff", upper=True, spacing=3),
], [NBX, NAL], .06))

# New York: a box in the middle that opens both ways.
w, h = 1640, 232
city("NYK", bar(w, h, .86, [
    *[p for s, i in SIDES for p in (
        P("box", 0 if i == 0 else 820, 0, 820, 176, background=f"linear-gradient(180deg, color-mix(in srgb, {s}0 92%, #fff), {s}0 50%, color-mix(in srgb, {s}0 78%, #000))", in_={**late(420, 860, {"scaleX": 0}), "origin": "0% 50%" if i else "100% 50%"}),
        pop(mir(w, 14, 190, i), 4, 190, 168, s, 760), word("{region}", mir(w, 216, 490, i), 12, 490, 48, 42, NA["name"], 860, side=s, color=f"{s}Ink", align="left" if i else "right", upper=True), word("{name}", mir(w, 216, 490, i), 54, 490, 80, 76, NA["name"], 900, side=s, color=f"{s}Ink", align="left" if i else "right", upper=True), word("{rec}", mir(w, 216, 490, i), 130, 490, 42, 38, NA["name"], 960, side=s, color=f"{s}Ink", align="left" if i else "right"))],
    P("box", 724, 0, 192, 176, background="#ffffff", in_=late(0, 340, {"scale": .3, "opacity": 0})), word("at", 724, 0, 192, 176, 84, NA["name"], 200, "#111214", upper=True),
    box(0, 176, w, 56, "#0a0a0b", 640, lambda t: late(640, 980, {"scaleY": 0})), word("{arena} | |  {city}, {state}", 100, 176, 1440, 56, 40, NA["name"], 980, "#ffffff", upper=True, spacing=3),
], [NA]))

# Phoenix: a thin frame of silver, its corners round, a tab on top.
w, h = 1600, 250
city("PHO", bar(w, h, .84, [
    box(520, 0, 560, 48, "linear-gradient(180deg, #f1f3f5, #a7adb4)", 300, lambda t: rise(300, 300, 40), radius=10), word("{home.region} {home.name} basketball", 540, 2, 520, 44, 28, PA["name"], 560, "#1d1160", upper=True),
    box(0, 44, w, 150, "linear-gradient(180deg, #ffffff, #9aa0a8 50%, #e4e7ea)", 0, lambda t: late(0, 420, {"scaleX": 0}), radius=22),
    *[p for s, i in SIDES for p in (
        box(6 if i == 0 else 803, 50, 791, 138, f"linear-gradient({90 if i == 0 else 270}deg, {s}0, color-mix(in srgb, {s}0 42%, #0a0812))", 200, lambda t: fade(200, 260), radius=17), pop(mir(w, 22, 190, i), 48, 190, 142, s, 320),
        word("{region}", mir(w, 226, 400, i), 62, 400, 42, 36, PI["name"], side=s, align="right" if i else "left", upper=True), word("{name}", mir(w, 226, 400, i), 100, 400, 80, 74, PA["name"], side=s, align="right" if i else "left", italic=True, upper=True), word("{rec}", mir(w, 626, 150, i), 60, 150, 120, 48, PA["name"], 560, side=s, color="#ffd9b8"))],
    box(420, 200, 760, 48, "rgba(13,9,24,.95)", 480, lambda t: rise(480, 300, -30), radius=10), word("{arena} - {city}, {state}", 440, 200, 720, 48, 32, PA["name"], 680, upper=True),
], [PA, PI]))

# Toronto: the road team on white, theirs on red, a white line over.
w, h = 1700, 236
city("TOR", bar(w, h, .88, [
    box(0, 0, w, 50, "#f4f4f4", 320, lambda t: late(320, 660, {"scaleX": 0})), word("{home.name} basketball |>| {arena} - {city}", 40, 0, 1620, 50, 34, TO["name"], 640, "#141416", upper=True, sub=34, subFont=TO["name"], subColor="#ce1141"),
    *[p for s, i in SIDES for p in (
        box(0 if i == 0 else 850, 50, 850, 186, "linear-gradient(180deg, #ffffff, #dadcdf)" if i == 0 else "linear-gradient(180deg, color-mix(in srgb, home0 90%, #fff), home0 50%, color-mix(in srgb, home0 80%, #000))", 0, lambda t: come(i)), pop(mir(w, 20, 200, i), 52, 200, 180, s),
        box(mir(w, 236, 520, i), 70, 520, 146, "linear-gradient(180deg, #26272b, #0b0b0c)", 220, lambda t: come(i, 220, 160)), word("{region}", mir(w, 256, 480, i), 80, 480, 48, 40, TO["name"], side=s, color="#c8cace", align="right" if i else "left", upper=True), word("{name} |{rec}", mir(w, 256, 480, i), 126, 480, 82, 66, TE["name"], side=s, align="right" if i else "left", upper=True, sub=40, subFont=TO["name"], subColor="#c8cace"))],
    P("box", 780, 82, 140, 122, background="#0b0b0c", in_=late(260, 560, {"scale": .3, "opacity": 0})), word("VS", 780, 82, 140, 122, 58, TE["name"], 520),
], [TO, TE]), False)

# Portland: a slanted badge in from each edge, opening to the whole of it.
w, h = 1680, 232
city("POR", bar(w, h, .88, [
    box(300, 0, 1080, 50, "#0b0b0c", 700, lambda t: rise(700, 320, 50), clip="polygon(1.5% 0, 100% 0, 98.5% 100%, 0 100%)"), word("{arena} - {city}", 330, 0, 1020, 50, 36, BI["name"], 940, upper=True, spacing=2),
    *[p for s, i in SIDES for p in (
        P("box", 130 if i == 0 else 830, 50, 720, 182, background=f"linear-gradient(180deg, color-mix(in srgb, {s}0 90%, #fff), {s}0 45%, color-mix(in srgb, {s}0 72%, #000))", clip="polygon(0 0, 100% 0, 95% 100%, 0 100%)" if i == 0 else "polygon(5% 0, 100% 0, 100% 100%, 0 100%)", in_={**late(420, 860, {"scaleX": 0}), "origin": "100% 50%" if i else "0% 50%"}),
        P("box", mir(w, 0, 260, i), 50, 260, 182, background="linear-gradient(180deg, #36393d, #0d0e0f)", clip="polygon(18% 0, 100% 0, 82% 100%, 0 100%)", in_=come(i, 0, 420, 420)), P("logo", mir(w, 50, 160, i), 58, 160, 166, side=s, in_=come(i, 0, 420, 420)),
        word("{region}", mir(w, 290, 520, i), 62, 520, 50, 44, BI["name"], 860, side=s, color=f"{s}Ink", align="right" if i else "left", upper=True), word("{name} |{rec}", mir(w, 276, 534, i), 108, 534, 110, 84, SN["name"], 900, side=s, color=f"{s}Ink", align="right" if i else "left", upper=True, sub=50, subFont=BI["name"], subColor=f"{s}Ink"))],
], [SN, BI]))

# The Lakers: a thin white frame, the road mark on white, theirs on purple,
# black glass between.
w, h = 1480, 170
city("LAL", bar(w, h, .76, [
    box(0, 0, w, h, "#ffffff", 0, lambda t: late(0, 420, {"scaleX": 0}), shadow="0 10px 24px rgba(0,0,0,.45)"), box(176, 6, 1128, 158, "linear-gradient(180deg, #2c2a33, #0b0a0f 50%, #000)", 160), box(1310, 6, 164, 158, "home0", 260, lambda t: fade(260)),
    pop(14, 12, 150, 146, "away"), pop(1317, 12, 150, 146, "home"),
    word("{away.name} |vs| {home.name}", 200, 14, 1080, 90, 74, "LO Sans Heavy", 420, upper=True, sub=50, subFont="LO Sans Semi", subColor="#cfc8dc"), word("{arena}", 200, 102, 1080, 52, 40, "LO Sans Semi", 540, "#e2dcec", upper=True, spacing=3),
], [HUMX, HUMS], .07))

# Utah: no box: white marks over a range of cut mountains, a color a side.
w, h = 1840, 420
hill = lambda s, i, k: "polygon(" + ", ".join(f"{(100 - x) if i else x}% {y}%" for x, y in (((0, 100), (0, 40), (8, 18), (15, 42), (26, 4), (37, 48), (48, 26), (60, 60), (74, 46), (88, 80), (100, 100)) if k == 0 else ((0, 100), (0, 66), (12, 44), (22, 70), (36, 40), (50, 74), (64, 60), (80, 86), (100, 100)))) + ")"
city("UTA", bar(w, h, .97, [
    *[p for s, i in SIDES for p in (
        P("box", mir(w, 0, 1120, i), 60, 1120, 360, background=f"linear-gradient(180deg, color-mix(in srgb, {s}0 58%, #fff), {s}0 80%)", opacity=.94, clip=hill(s, i, 0), in_=late(i * 80, 620 + i * 80, {"y": 330, "opacity": 0})),
        P("box", mir(w, 0, 1120, i), 60, 1120, 360, background=f"linear-gradient(180deg, {s}0, color-mix(in srgb, {s}0 48%, #000))", opacity=.96, clip=hill(s, i, 1), in_=late(120 + i * 80, 760 + i * 80, {"y": 330, "opacity": 0})),
        P("logo", mir(w, 30, 270, i), 96, 270, 236, side=s, ink="#ffffff", inkAs="lines", in_=late(500, 940, {"y": 90, "opacity": 0})),
        word("{region}", mir(w, 320, 400, i), 216, 400, 60, 48, UN["name"], 760, side=s, align="right" if i else "left", shadow=SH), word("{name} |{rec}", mir(w, 320, 440, i), 270, 440, 96, 78, UM["name"], 820, side=s, align="right" if i else "left", upper=True, shadow=SH, sub=42, subFont=UN["name"], subColor="#ffffff"))],
    word("{arena}", 720, 300, 400, 60, 50, UM["name"], 900, shadow=SH, upper=True), word("{city}", 720, 356, 400, 46, 38, UN["name"], 960, shadow=SH),
], [UM, UN], .0))

# Brooklyn's and Dallas's, none seen in theirs: in their own type and colors.
w, h = 1500, 176
city("BRK", bar(w, h, .8, [
    box(0, 0, w, h, "#0a0a0b", 0, lambda t: late(0, 400, {"scaleX": 0})), *[p for s, i in SIDES for p in (box(mir(w, 0, 190, i), 0, 190, h, "#ffffff", 160, lambda t: come(i, 160, 200)), pop(mir(w, 18, 154, i), 14, 154, 148, s), word("{name}", mir(w, 214, 440, i), 10, 440, 104, 96, BN["name"], side=s, align="right" if i else "left", upper=True), word("{rec}", mir(w, 214, 440, i), 108, 440, 54, 48, BN["name"], 520, "#a9acb1", side=s, align="right" if i else "left"))],
    box(664, 0, 172, 116, "#0a63e8", 240, drop), word("at", 664, 4, 172, 112, 84, BN["name"], 480, upper=True), word("{arena}", 540, 122, 420, 46, 36, BN["name"], 560, "#d7dadf", upper=True, spacing=2),
], [BN]), False)
w, h = 1640, 214
city("DAL", bar(w, h, .86, [
    box(0, 0, w, 158, STEEL, 0, lambda t: late(0, 420, {"scaleX": 0}), radius=10), *[p for s, i in SIDES for p in (
        box(6 if i == 0 else 922, 6, 712, 146, f"linear-gradient(180deg, color-mix(in srgb, {s}0 86%, #fff), {s}0 50%, color-mix(in srgb, {s}0 70%, #000))", 200, lambda t: come(i, 200, 160), radius=6), pop(mir(w, 24, 170, i), 2, 170, 154, s, shadow="0 6px 10px rgba(0,0,0,.4)"),
        word("{region}", mir(w, 210, 500, i), 14, 500, 44, 38, FG["name"], side=s, color=f"{s}Ink", align="right" if i else "left", upper=True), word("{name} |{rec}", mir(w, 210, 500, i), 54, 500, 90, 70, OX["name"], side=s, color=f"{s}Ink", align="right" if i else "left", upper=True, sub=42, subFont=FG["name"], subColor=f"{s}Ink"))],
    box(724, 6, 192, 146, "linear-gradient(180deg, #1b2230, #0b0d12)", 260, drop), word("AT", 724, 6, 192, 146, 62, OX["name"], 520, "#dfe4e9"), box(360, 162, 920, 52, "#0b0d12", 420, drop, radius=8), word("{arena} - {city}, {state}", 380, 162, 880, 52, 34, OU["name"], 620, upper=True),
], [OU, OX, FG]))


if __name__ == "__main__":
    for t in NAME:
        f = f"{BB}/opens/local-{t.lower()}.json"
        d = json.load(open(f)) if os.path.exists(f) else {}
        d["name"] = {"teamColors": OWN, **NAME[t]}
        if t in CARDS:
            d["cards"] = CARDS[t]
        if t in BAR:
            d["matchup"], over = {"teamColors": OWN, **BAR[t][0]}, BAR[t][1]
            d.setdefault("open", {})
            if over:
                d["open"]["over"] = "city"
            else:
                d["open"].pop("over", None)
        elif t == "WAS":
            d["matchup"]["teamColors"] = OWN
        save(f"local-{t.lower()}", d)
