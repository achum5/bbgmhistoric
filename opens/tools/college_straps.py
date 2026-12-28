# WHAT EACH COLLEGE NETWORK PUTS UP IN THE BUILDING before a game: the strap
# under a man warming up (`name`) and the look of its boards (`cards`), off
# stills of its own (project files threads/broadcast-opens, real-stills.tar.gz).
# Run after espn_college.py and college.py: added to their files.
# ESPN's, SEC Network's, ACC Network's: a box in the school's color, its corner
# round, black where the writing is and its foot in the color again; their
# boards smoked silver. CBS's: its lineups' white head, navy rows, a dark strip
# and a white one. March Madness's: a sheet of glass, the school's color in the
# lettering. FOX's: none seen, made of its opening's boards, navy and
# orange, in its score bug's own type.
from olib import *
from straps import M, UP, NOTE, LATE, box, say, logo, drop, cells, strap

COL = json.load(open(f"{BB}/college/networks/espn.json"))["leadIn"]["matchup"]
SIDES = COL["teamColors"]
LI = {f["name"].split()[-1]: f for f in COL["fonts"]}  # Name, Bold, Medium, Regular
NAME, BOLD, MED = LI["Name"], LI["Bold"], LI["Medium"]
MONT8, MONT6 = woff("CB Mont ExtraBold", "Montserrat:wght@800"), woff("CB Mont SemiBold", "Montserrat:wght@600")
COND, CONDM, CONDI = woff("CB Cond Bold", "Barlow Condensed:wght@700"), woff("CB Cond Medium", "Barlow Condensed:wght@500"), woff("CB Cond Italic", "Barlow Condensed:ital,wght@1,600")
SAIN = next(f for f in json.load(open(f"{BB}/college/networks/fox.json"))["scoreBug"]["fonts"] if f["name"] == "FOX Saira Name")
MARK = {s: json.load(open(f"{BB}/college/networks/{s}.json")).get("logo") for s in ("espn", "sec-network", "acc-network", "cbs")}

# ---- ESPN's three
w, h = 1240, 214
espn = strap(w, h, .56, [
    box(0, 0, w, h, "linear-gradient(180deg, color-mix(in srgb, away0 84%, #fff), away0 40%, color-mix(in srgb, away0 66%, #000))", 0, radius="0 30px 0 0", shadow="0 6px 18px rgba(0,0,0,.45)"),
    box(0, 0, 250, h, "radial-gradient(70% 90% at 50% 100%, rgba(255,255,255,.28), rgba(0,0,0,.5) 75%)", 80, lambda t: fade(t, 260)),
    box(252, 7, w - 260, 146, "linear-gradient(180deg, #26272b, #0c0d10 60%, #050607)", 140, radius="0 24px 0 0"),
    box(0, h - 5, w, 3, "linear-gradient(90deg, rgba(255,255,255,0), rgba(255,255,255,.9) 25%, rgba(255,255,255,.2) 70%)", 240),
    logo(26, 26, 200, 160),
    say("{first} {last}", 280, 14, w - 310, 78, 64, NAME["name"], 340, **UP),
    say("{figs}", 280, 92, w - 310, 54, 42, BOLD["name"], 440, "#f1f1ef", needs="{fig0}", **UP),
    say(LATE, 280, 157, 400, 52, 35, BOLD["name"], 520, "awayInk", needs=LATE, **UP),
    say(NOTE, 690, 157, w - 730, 52, 35, MED["name"], 580, "awayInk", "right", needs=NOTE, **UP),
], [NAME, BOLD, MED], teamColors=SIDES)
SMOKE = lambda mark: {"font": NAME["name"], "bodyFont": MED["name"], "upper": True, "fontScale": .92, "background": "linear-gradient(180deg, rgba(38,39,42,.96), rgba(12,13,15,.96))", "radius": .5, "shadow": "0 0.6em 2em rgba(0,0,0,.6)", "ink": "#f6f6f4", "dim": "#b9bcc2",
                      "head": "linear-gradient(180deg, #8f9297, #4c4e53 45%, #2a2b2f)", "headInk": "#ffffff", **({"mark": mark} if mark else {}), "edge": "linear-gradient(90deg, #55585e, #f4f5f7 40%, #55585e)", "rule": "rgba(255,255,255,.12)",
                      "team": "linear-gradient(180deg, color-mix(in srgb, teamMain 82%, #fff), teamMain 45%, color-mix(in srgb, teamMain 60%, #000))", "teamInk": "teamMainInk", "lead": "teamMain", "leadInk": "teamMainInk", "meter": "teamMain", "track": "rgba(255,255,255,.12)", "label": "transparent", "labelInk": "#d5d7db"}

# ---- CBS
w, h = 1300, 210
BLUE = "linear-gradient(180deg, #2f6be0, #1746ab)"
cbs = strap(w, h, .56, [
    box(0, 0, 230, 160, "linear-gradient(120deg, away0, color-mix(in srgb, away0 70%, #000))", 0, shadow="0 6px 18px rgba(0,0,0,.4)"),
    box(230, 0, w - 230, 160, "linear-gradient(180deg, #0d4377, #082c52)", 60, shadow="0 6px 18px rgba(0,0,0,.4)"),
    box(218, 0, 46, 160, "#ffffff", 120, clip="polygon(0 0, 22% 0, 100% 50%, 22% 100%, 0 100%, 78% 50%)"),
    logo(20, 8, 190, 144),
    say("{number}", 280, 14, 104, 132, 74, MONT8["name"], 280, "#b9cbe0", "center"),
    say("{first}", 404, 16, 456, 50, 38, MONT6["name"], 320, "#dfe9f4", **UP), say("{last}", 404, 62, 456, 84, 66, MONT8["name"], 360, **UP),
    *cells(880, 8, 134, 144, 3, MONT8["name"], 52, MONT6["name"], 26, 420, dim="#b9cbe0", squeeze=.6),
    box(0, 160, w, 50, "linear-gradient(180deg, #fbfbf7, #dcdfda)", 200),
    say(LATE, 24, 162, 520, 46, 31, MONT8["name"], 520, "#1d2024", needs=LATE, **UP),
    say(NOTE, 560, 162, w - 584, 46, 31, MONT6["name"], 580, "#1d2024", "right", needs=NOTE, **UP),
], [MONT8, MONT6], teamColors=SIDES)
CBS = {"font": MONT8["name"], "bodyFont": MONT6["name"], "upper": True, "fontScale": .8, "background": "linear-gradient(180deg, #0d4377, #082c52)", "radius": 0, "shadow": "0 0.6em 2em rgba(0,0,0,.55)", "ink": "#ffffff", "dim": "#b9cbe0",
       "head": "linear-gradient(180deg, #fdfdfa, #e3e6e1)", "headInk": "#1d2024", "edge": BLUE, "rule": "rgba(255,255,255,.2)", "team": "linear-gradient(120deg, teamMain, color-mix(in srgb, teamMain 72%, #000))", "teamInk": "teamMainInk",
       "lead": "teamMain", "leadInk": "teamMainInk", "meter": "teamMain", "track": "rgba(255,255,255,.14)", "label": "#1b1d20", "labelInk": "#ffffff"}

# ---- March Madness
w, h = 1240, 214
GLASS = "linear-gradient(170deg, rgba(250,252,253,.95), rgba(219,227,232,.93))"
mm = strap(w, h, .56, [
    box(150, 16, w - 150, h - 16, GLASS, 0, shadow="0 8px 22px rgba(0,0,0,.35)"),
    box(150, 16, 14, h - 16, "away0", 80, drop), logo(0, 0, 236, 210, 120, shadow="0 0 0 #fff"),
    say("{number}", 262, 40, 84, 84, 58, COND["name"], 280, "awayInk", "center", background="away0"),
    say("{first}", 370, 26, 440, 52, 46, CONDM["name"], 320, "away0", **UP), say("{last}", 370, 66, 440, 84, 82, COND["name"], 360, "away0", **UP),
    *cells(836, 30, 98, 116, 4, COND["name"], 66, CONDM["name"], 32, 420, color="#1c2227", dim="#525c64"),
    box(262, 152, w - 290, 3, "away0", 240),
    say(LATE, 262, 160, 420, 48, 38, COND["name"], 520, "#1c2227", needs=LATE, **UP),
    say(NOTE, 690, 160, w - 718, 48, 38, CONDI["name"], 580, "away0", "right", needs=NOTE, **UP),
], [COND, CONDM, CONDI], teamColors=SIDES)
MM = {"font": COND["name"], "bodyFont": CONDM["name"], "upper": True, "fontScale": 1.12, "background": GLASS, "radius": 0, "shadow": "0 0.6em 2em rgba(0,0,0,.4)", "ink": "#1c2227", "dim": "#525c64",
      "head": "linear-gradient(180deg, #ffffff, #e8eef1)", "headInk": "#1c2227", "edge": "linear-gradient(90deg, #0067b1, #39a7e0)", "rule": "rgba(28,34,39,.16)", "team": "teamMain", "teamInk": "teamMainInk", "lead": "teamMain", "leadInk": "teamMainInk",
      "meter": "teamMain", "track": "rgba(28,34,39,.12)", "label": "transparent", "labelInk": "#525c64"}

# ---- FOX
w, h = 1260, 214
BOARD = "linear-gradient(176deg, #ffffff, #dfe6ec 60%, #cfd9e2)"
NAVY = "linear-gradient(180deg, #0a4578, #04305a)"
fox = strap(w, h, .56, [
    box(0, 0, w, 150, BOARD, 0, shadow="0 8px 22px rgba(0,0,0,.35)"), box(0, 0, 220, 150, "linear-gradient(160deg, away0, color-mix(in srgb, away0 62%, #000))", 80), box(220, 0, 10, 150, "#f7a64a", 160, drop),
    logo(20, 6, 180, 138),
    say("{first}", 256, 12, 540, 48, 36, MONT8["name"], 300, "#0b2f5c", **UP), say("{last}", 256, 52, 540, 92, 78, SAIN["name"], 340, "#0b2f5c", **UP),
    *cells(816, 8, 108, 134, 4, SAIN["name"], 62, MONT8["name"], 25, 420, color="#04305a", dim="#4b6580"),
    box(0, 150, w, 64, NAVY, 180), box(0, 208, w * .4, 6, "#2fb7e8", 320), box(w * .4, 208, w * .14, 6, "#f7a64a", 420),
    say(LATE, 26, 154, 480, 50, 32, MONT8["name"], 520, "#fff", needs=LATE, **UP),
    say(NOTE, 520, 154, w - 546, 50, 32, MONT8["name"], 580, "#8fd4f3", "right", needs=NOTE, **UP),
], [SAIN, MONT8], teamColors=SIDES)
FOX = {"font": SAIN["name"], "bodyFont": MONT6["name"], "upper": True, "fontScale": 1, "background": BOARD, "radius": 0, "shadow": "0 0.6em 2em rgba(0,0,0,.45)", "ink": "#0b2f5c", "dim": "#4b6580", "head": NAVY, "headInk": "#ffffff",
       "edge": "linear-gradient(90deg, #2fb7e8 60%, #f7a64a 60%)", "rule": "rgba(11,47,92,.16)", "team": "linear-gradient(160deg, teamMain, color-mix(in srgb, teamMain 62%, #000))", "teamInk": "teamMainInk", "lead": "teamMain", "leadInk": "teamMainInk",
       "meter": "teamMain", "track": "rgba(11,47,92,.12)", "label": "transparent", "labelInk": "#4b6580"}

if __name__ == "__main__":
    for id, name, cards in [(f"college-{s}", espn, SMOKE(MARK[s])) for s in ("espn", "sec-network", "acc-network")] + [("college-cbs", cbs, CBS), ("college-march-madness", mm, MM), ("college-fox", fox, FOX)]:
        save(id, {**json.load(open(f"{BB}/opens/{id}.json")), "name": name, "cards": {"teamColors": SIDES, **cards}})
