# PRIME VIDEO'S NBA OPENING (Thursdays): off Alex's recording of the Warriors
# at the Raptors and a still of its title. The mark in front of the ball in
# blue ribs and a panel of blue cloth, over a black floor with rings of light;
# then the two teams' marks edged in gold on tufted black cloth, as its bar
# over the arena has them. A star's strap is his team's cloth, his card black
# and white over the boards, the wipe long gold ribs in the team's color with
# its name across.
from olib import *

B2 = "https://raw.githubusercontent.com/achum5/bbgmhistoric/main/bugs/"
F = [{"name": "Archivo Expanded Black", "src": B2 + "782d12296bc29f6f.woff2"}, {"name": "Archivo Expanded ExtraBold", "src": B2 + "a544b5cc524e4061.woff2"}, {"name": "Barlow Medium", "src": B2 + "e0952c835fe03e93.woff2"}, woff("PR Wide", "Archivo:wdth,wght@125,400"), woff("PR Bold", "Archivo:wdth,wght@112,700")]
BLK, XB, MED, REG, BLD = "Archivo Expanded Black", "Archivo Expanded ExtraBold", "Barlow Medium", "PR Wide", "PR Bold"
GOLD = "1.6px 0 0 #c4a35f, -1.6px 0 0 #c4a35f, 0 1.6px 0 #c4a35f, 0 -1.6px 0 #c4a35f, 0 22px 26px rgba(0,0,0,.7)"
T = mv

title = scene([
    img("prm-room", -60, -34, 2040, 1148, bleeds=True, in_=T((0, {"scale": 1.45, "x": 160, "ease": "cubic-bezier(.1,.7,.3,1)"}), (900, {"scale": 1.12, "x": 30, "ease": "linear"}), (3400, {"scale": 1.0, "x": -20}))),
    img("prm-panel", 150, 90, 740, 499, bleeds=True, in_=T((0, {"opacity": 1, "x": 1500, "y": -240, "scale": 2.6, "swing": -70, "turn": 14, "ease": "cubic-bezier(.15,.75,.25,1)"}), (1000, {"x": 0, "y": 0, "scale": 1, "swing": 26, "turn": 5, "ease": "linear"}), (3400, {"x": -50, "y": -8, "swing": 34, "turn": 3}))),
    img("prm-hoop", 980, -90, 800, 800, bleeds=True, in_=T((0, {"x": -900, "y": 260, "scale": 3.4, "swing": 80, "turn": -50, "ease": "cubic-bezier(.15,.75,.25,1)"}), (1100, {"x": 0, "y": 0, "scale": 1, "swing": -30, "turn": 6, "ease": "linear"}), (3400, {"x": 40, "y": -10, "swing": -20, "turn": 14}))),
    P("box", 660, 830, 600, 90, background="radial-gradient(50% 50% at 50% 50%, rgba(0,0,0,.8), rgba(0,0,0,0))", bleeds=True, in_=fade(760, 300)),
    img("prm-mark", 960 - 340, 388, 680, 459, bleeds=True, in_=T((0, {"opacity": 0, "scale": 3.2, "swing": 60, "y": -160}), (560, {"opacity": 0, "scale": 3.2, "swing": 60, "y": -160, "ease": E}), (680, {"opacity": 1}), (1280, {"opacity": 1, "scale": 1, "swing": 10, "y": 0, "ease": "linear"}), (3400, {"scale": 1.06, "swing": -4}))),
    P("box", -500, -300, 700, 1700, background="linear-gradient(90deg, rgba(255,255,255,0), rgba(220,235,255,.55), rgba(255,255,255,0))", bleeds=True, in_=T((0, {"opacity": 0, "x": -300, "turn": 14}), (1300, {"opacity": 0, "x": -300, "turn": 14}), (1301, {"opacity": 1, "x": -100, "turn": 14, "ease": "ease-in-out"}), (1850, {"x": 2300, "turn": 14}))),
], ms=3000, background="#050608", font=BLK, fonts=F)

ps = [img("prm-cloth", 0, 0, W, H, bleeds=True, clip=c, in_=T((0, {"x": d, "ease": E}), (420, {"x": 0})), out=T((0, {"x": 0, "ease": EIN}), (420, {"x": d}))) for c, d in (("inset(0 49.95% 0 0)", -1500), ("inset(0 0 0 49.95%)", 1500))]
for s, cx, way in (("away", 480, -1), ("home", 1440, 1)):
    slide = dict(in_=T((0, {"x": way * 1500, "ease": E}), (520, {"x": 0})), out=T((0, {"x": 0, "ease": EIN}), (420, {"x": way * 1500})))
    side = 90 if s == "away" else 270
    ps.append(P("box", 0 if s == "away" else 1150, 0, 770, 1080, background=f"linear-gradient({side}deg, {s}0, color-mix(in srgb, {s}0 82%, transparent) 60%, transparent)", bleeds=True, **slide))

    for k, (dx, ink) in enumerate(((16, "#1c1509"), (9, "#7d6231"), (0, None))):
        ps.append(P("logo", cx - 290 - way * dx, 160 + dx * .4, 580, 520, side=s, ink=ink, shadow=GOLD if k == 2 else None, bleeds=True, in_=T((0, {"opacity": 0, "scale": .3, "swing": way * 200}), (180, {"opacity": 0, "scale": .3, "swing": way * 200, "ease": E}), (300, {"opacity": 1}), (980, {"scale": 1, "swing": way * 14, "ease": "linear"}), (3600, {"swing": way * 4})), out=T((0, {"scale": 1, "opacity": 1, "x": 0, "ease": EIN}), (400, {"x": way * 1300, "scale": 1.5}))))
    ps.append(txt("{region}", cx - 330, 742, 660, 44, 36, MED, side=s, color="#cfd3da", spacing=7, upper=True, squeeze=.6, in_=late(680, 940, {"y": 24, "opacity": 0}), out=gone(0, 160)))
    ps.append(P("text", cx - 350, 790, 700, 110, side=s, text="{name}", size=104, font=BLK, color="#fff", align="center", upper=True, squeeze=.55, in_=mv((0, {"y": 115}), (720, {"y": 115, "ease": E}), (1080, {"y": 0}), inside=True), out=gone(0, 160)))
    ps.append(P("box", cx - 200, 906, 400, 5, background="linear-gradient(90deg, rgba(194,162,99,0), #c2a263 50%, rgba(194,162,99,0))", in_=T((0, {"scaleX": 0}), (860, {"scaleX": 0, "ease": E}), (1260, {"scaleX": 1})), out=gone(0, 160)))
ps.append(img("prm-mark", 960 - 150, 352, 300, 203, in_=T((0, {"opacity": 0, "scale": 2.2, "swing": 90}), (300, {"opacity": 0, "scale": 2.2, "swing": 90, "ease": E}), (420, {"opacity": 1}), (900, {"scale": 1, "swing": 0})), out=T((0, {"opacity": 1, "scale": 1, "ease": EIN}), (300, {"opacity": 0, "scale": 2.6}))))
ps.append(txt("{arena} |{city}, {state}", 460, 978, 1000, 50, 30, XB, color="#14161a", background="#f2f2f2", upper=True, sub=30, subFont=REG, hug=[26, 26], in_=late(980, 1240, {"y": 60, "opacity": 0}), out=gone(0, 160)))
hold = scene(ps, ms=3000, font=BLK, fonts=F)

wipe = scene([
    *(
        P("box", -400, -300, 2720, 1700, background="away0", bleeds=True, in_=T((0, {"x": -2900, "ease": "cubic-bezier(.2,.7,.3,1)"}), (340, {"x": 0}), (760, {"x": 0, "ease": "cubic-bezier(.7,0,.8,.3)"}), (1100, {"x": 2900}))),
        img("prm-ribs", -400, -300, 2720, 1530, bleeds=True, in_=T((0, {"x": -2900, "ease": "cubic-bezier(.2,.7,.3,1)"}), (340, {"x": -40}), (760, {"x": 40, "ease": "cubic-bezier(.7,0,.8,.3)"}), (1100, {"x": 2940})))),
    txt("{name}", 60, 420, 1800, 260, 250, BLK, side="away", upper=True, squeeze=.4, shadow="0 6px 30px rgba(0,0,0,.45)", bleeds=True, in_=T((0, {"x": -2100, "ease": "cubic-bezier(.2,.7,.3,1)"}), (430, {"x": -30, "ease": "linear"}), (760, {"x": 40, "ease": "cubic-bezier(.7,0,.8,.3)"}), (1100, {"x": 2500}))),
], font=BLK, fonts=F)

rows = []
for k in range(4):
    y = 356 + k * 142; t = 620 + k * 80
    a = dict(side="away", slot=0)
    rows += [txt(f"{{stat{k}}}", 860, y, 260, 100, 32, BLD, align="right", color="#d6d8dc", upper=True, squeeze=.55, in_=late(t, t + 280, {"opacity": 0, "y": 26}), **a),
             txt(f"{{val{k}}}", 1160, y, 240, 100, 70, XB, align="center", squeeze=.5, in_=late(t + 40, t + 320, {"opacity": 0, "y": 26}), **a),
             txt(f"{{note{k}}}", 1410, y, 280, 100, 40, XB, align="center", upper=True, squeeze=.45, in_=late(t + 80, t + 360, {"opacity": 0, "y": 26}), **a)]
card = lambda dy: late(120, 560, {"y": dy, "opacity": 0})
star = scene([
    img("prm-wood", 0, 0, W, H, bleeds=True, in_=T((0, {"scale": 1.14, "ease": "linear"}), (7000, {"scale": 1.0}))),
    P("box", 210, 240, 1500, 730, background="#1d1e21", in_=card(80)),
    img("prm-quilt", 850, 240, 860, 730, fit="cover", in_=card(80)),
    P("box", 210, 240, 640, 730, background="linear-gradient(160deg, away0, color-mix(in srgb, away0 55%, #000))", in_=card(80)),
    P("logo", 190, 250, 560, 560, side="away", clip="inset(0 0 0 4%)", in_=late(300, 700, {"scale": 1.3, "opacity": 0}, {"opacity": .95, "scale": 1})),
    P("portrait", 290, 262, 540, 708, side="away", slot=0, shadow="0 0 26px rgba(0,0,0,.6)", in_=late(420, 860, {"y": 60, "opacity": 0})),
    P("box", 210, 830, 640, 140, background="linear-gradient(90deg, rgba(8,10,16,.88), rgba(8,10,16,.6) 70%, rgba(8,10,16,0))", in_=fade(620, 260)),
    txt("{number}", 232, 790, 56, 48, 32, XB, side="away", slot=0, color="#111", background="#f2f2f2", in_=fade(700, 220)),
    txt("{first}", 232, 846, 560, 46, 42, REG, align="left", side="away", slot=0, upper=True, squeeze=.6, in_=late(660, 940, {"x": -40, "opacity": 0})),
    txt("{last}", 232, 888, 560, 72, 72, XB, align="left", side="away", slot=0, upper=True, squeeze=.5, in_=late(700, 980, {"x": -40, "opacity": 0})),
    P("box", 210, 110, 1500, 90, background="linear-gradient(180deg,#25272b,#0c0d0f)", in_=late(60, 420, {"y": -60, "opacity": 0})),
    txt("{first} {last}", 230, 112, 1460, 86, 68, XB, side="away", slot=0, upper=True, squeeze=.5, in_=fade(360, 240)),
    P("box", 210, 200, 1500, 44, background="#f4f4f4", in_=T((0, {"scaleX": 0}), (300, {"scaleX": 0, "ease": E}), (640, {"scaleX": 1}))),
    txt("{label}", 230, 200, 1460, 44, 31, BLD, side="away", slot=0, color="#141519", upper=True, in_=fade(560, 200)),
    *rows,
], font=XB, fonts=F, background="#241c12")

name = {"width": 1120, "height": 200, "span": .583, "place": "left", "bottom": .066, "font": XB, "fonts": F, "pieces": [
    P("box", 0, 20, 1120, 160, background="linear-gradient(90deg, away0, color-mix(in srgb, away0 86%, #000))", in_=T((0, {"scaleX": 0, "ease": E}), (420, {"scaleX": 1}), origin="0% 50%"), out=T((0, {"scaleX": 1, "ease": EIN}), (300, {"scaleX": 0}), origin="0% 50%")),
    img("prm-quilt", 0, 20, 1120, 160, fit="cover", in_=fade(300, 240), out=gone(0, 160)),
    *[P("box", 0, y, 1120, 4, background="linear-gradient(90deg,#c2a263,#7a6237)", in_=T((0, {"scaleX": 0, "ease": E}), (420, {"scaleX": 1}), origin="0% 50%"), out=gone(0, 200)) for y in (18, 178)],
    P("logo", 40, -6, 226, 212, side="away", bleeds=True, shadow=GOLD.rsplit(", 0 22px", 1)[0] + ", 0 6px 10px rgba(0,0,0,.6)", in_=late(200, 560, {"scale": .5, "opacity": 0}), out=gone(0, 180)),
    txt("{first}|{last}", 320, 36, 760, 74, 58, REG, align="left", side="away", slot=0, upper=True, sub=58, subFont=XB, squeeze=.5, shadow="0 2px 6px rgba(0,0,0,.5)", in_=late(420, 680, {"y": 30, "opacity": 0}), out=gone(0, 140)),
    txt("{val0} {stat0}, {label}", 320, 104, 760, 60, 40, XB, align="left", side="away", slot=0, upper=True, squeeze=.5, shadow="0 2px 6px rgba(0,0,0,.5)", in_=late(500, 760, {"y": 30, "opacity": 0}), out=gone(0, 140)),
]}
save("nba-prime", {"open": {"title": title, "hold": hold}, "wipe": wipe, "star": star, "name": name})
