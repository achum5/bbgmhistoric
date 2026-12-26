# A TEAM'S MARK AS A THING, for the local broadcasts' openings: cut from its
# logo (LOGOS: a folder of them, <team>.png, as team-info.json has them),
# given thickness, a rim and light on its edges.
import os
import numpy as np
from PIL import Image
from scipy.ndimage import distance_transform_edt, gaussian_filter, label, zoom
LOGOS = os.environ.get("LOGOS", "/tmp/o/srv/logos")
HERE = os.path.dirname(os.path.abspath(__file__)); BB = os.path.abspath(f"{HERE}/../..")
hexa = lambda h: np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)], "f4")


def biggest(a):
    lab, k = label(a[..., 3] > .5)
    if k > 1:
        n = np.bincount(lab.ravel()); n[0] = 0; a = a.copy(); a[..., 3] *= gaussian_filter((lab == n.argmax()).astype("f4"), .6) > .3
    return a


# Which part of the logo a broadcast stands up: box (l, t, r, b) or `poly`, the part in
# one piece (`one`), a disc (cx, cy, r in widths) with rings put round it.
CUT = {
    "CHI": dict(poly=((.05, .2), (.135, .2), (.145, .375), (.27, .412), (.73, .412), (.79, .375), (.80, .2), (.95, .2), (1, 1), (0, 1)), bare=1, one=1), "CLE": dict(box=(.22, .45, .78, .78), nodark=1, one=1), "MEM": dict(box=(0, 0, 1, .715), one=1),
    "MIN": dict(file=f"{BB}/logos/nba/MIN-2027.png", disc=(.5, .5, .325), rings=(("#ffffff", .03), ("#1f8f3f", .055), ("#eef2f4", .02))),
    "NOP": dict(box=(0, 0, 1, .64), one=1), "OKC": dict(poly=((.19, .425), (.35, .385), (.5, .374), (.65, .385), (.82, .43), (.85, .47), (1, .47), (1, 1), (0, 1), (0, .6), (.19, .6)), one=1),
    "DEN": dict(disc=(.5, .5, .318), rings=(("#8b2131", .028), ("#fec524", .055))), "WAS": dict(disc=(.5, .5, .33), rings=(("#c8102e", .02), ("#e9edf2", .05))),
    "GSW": dict(disc=(.4985, .475, .455)), "TOR": dict(disc=(.5, .5, .30)), "IND": dict(disc=(.5, .5, .295), rings=(("#002d62", .02), ("#fdbb30", .055))),
    "LAC": dict(disc=(.5, .5, .33), rings=(("#0c2340", .05), ("#c8102e", .025))), "MIA": dict(box=(0, 0, 1, .735), one=1),
    "HOU": dict(file=f"{BB}/logos/nba/HOU-2027.png", box=(.33, .30, .67, .82), light=1, one=1), "ORL": dict(disc=(.585, .5, .222), left=(.45, .18, .72)),
}


def mark(t, size=640):
    """The logo's part, straight on, `size` across at most."""
    c = CUT.get(t, {}); im = Image.open(c.get("file", f"{LOGOS}/{t}.png")).convert("RGBA")
    k = max(1, 900 / max(im.size)); im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    if "box" in c:
        l, u, r, b = c["box"]; im = im.crop((round(l * im.width), round(u * im.height), round(r * im.width), round(b * im.height)))
    a = np.asarray(im).astype("f4") / 255; h, w = a.shape[:2]
    if c.get("nodark"):
        a = a.copy(); a[..., 3] *= np.clip((a[..., :3].max(-1) - .2) / .12, 0, 1)
    if "poly" in c:
        from PIL import ImageDraw
        m = Image.new("L", (w, h)); ImageDraw.Draw(m).polygon([(x * w, y * h) for x, y in c["poly"]], fill=255); a = a.copy(); a[..., 3] *= np.asarray(m).astype("f4") / 255
    if c.get("light"):
        a = a.copy(); a[..., 3] *= np.clip((a[..., 1] - .45) / .3, 0, 1); a[..., :3] = hexa("#c8102e")
    if "disc" in c:
        cx, cy, r = c["disc"]; yy, xx = np.mgrid[0:h, 0:w]; d = np.hypot(xx - cx * w, yy - cy * h) / w
        R = r + sum(x[1] for x in c.get("rings", ())); S = int(R * w * 2) + 6
        L = c.get("left"); keepl = (xx < L[0] * w) * (yy > L[1] * h) * (yy < L[2] * h) * np.clip((a[..., :3].max(-1) - .3) / .15, 0, 1) if L else np.zeros((h, w))
        o = a.copy(); o[..., 3] *= np.maximum(np.clip((r - d) * w + .5, 0, 1), keepl)
        at = r
        for col, wd in c.get("rings", ()):
            m = np.clip((at + wd - d) * w + .5, 0, 1) * np.clip((d - at) * w + .5, 0, 1); o[..., :3] = o[..., :3] * (1 - m[..., None]) + hexa(col) * m[..., None]; o[..., 3] = np.maximum(o[..., 3], m); at += wd
        a = o
    if c.get("bare"):
        # (its white surround off: what white there is that the outside reaches)
        from scipy.ndimage import label
        w_ = np.pad((a[..., :3].min(-1) > .5) | (a[..., 3] < .5), 1, constant_values=True); lab, _ = label(w_)
        a = a.copy(); a[..., 3] *= 1 - np.clip(gaussian_filter((lab == lab[0, 0])[1:-1, 1:-1].astype("f4"), 1), 0, 1)
    if c.get("one"):
        a = biggest(a)
    ys, xs = np.nonzero(a[..., 3] > .1); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    im = Image.fromarray((a.clip(0, 1) * 255).astype("u1"), "RGBA"); k = size / max(im.size)
    return im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)


def medal(im, deep=22, way=(.45, 1.0), side="#5a5f66", rim="#e9edf1", rimw=5, gloss=.5, tint=None):
    """It, standing: cut `deep` px thick (its side showing `way`), a rim of
    metal, its edges and its colors' own edges raised to a light up left."""
    P = deep + rimw * 2 + 8; W, H = im.width + P * 2, im.height + P * 2
    c = np.zeros((H, W, 4), "f4"); c[P:P + im.height, P:P + im.width] = np.asarray(im).astype("f4") / 255
    al = c[..., 3]; d_out = distance_transform_edt(al < .5); rimm = np.clip(rimw - d_out + .5, 0, 1); full = np.maximum(al, rimm)
    lum = c[..., :3].mean(-1)
    # height: domed at its edge, each color its own step
    inn = distance_transform_edt(full > .5); hgt = np.minimum(inn, 14) ** .7 * 1.1 + gaussian_filter(lum * al, 1.4) * 5
    gy, gx = np.gradient(gaussian_filter(hgt, 1.1)); lit = np.clip((-gx * .55 - gy * .85) * .55, -1, 1) * -1
    base = c[..., :3] * al[..., None] + hexa(rim) * (1 - al[..., None]) if rimw else c[..., :3]
    if tint is not None:
        g = lum[..., None]; base = np.where(al[..., None] > 0, hexa(tint) * (.35 + g), base)
    yy, xx = np.mgrid[0:H, 0:W].astype("f4")
    sweep = np.exp(-(((xx * .8 + yy) / (W * .8 + H) - .33) / .07) ** 2) * .28 + np.clip(.5 - yy / H, 0, 1) * .22
    f = base * (1 - .5 * np.clip(-lit, 0, 1)[..., None]); f = f + (np.clip(lit, 0, 1) * .55 + sweep * gloss)[..., None] * (1 - f)
    f *= (1 - np.clip((yy / H - .6), 0, 1) * .35)[..., None]
    out = np.zeros((H, W, 4), "f4")
    s0 = hexa(side)
    for k in range(deep, 0, -1):
        dx, dy = way[0] * k, way[1] * k; m = np.roll(np.roll(full, int(round(dy)), 0), int(round(dx)), 1)[..., None]
        sh = .32 + .75 * (1 - k / deep) ** 1.4 + .35 * np.exp(-((k / deep - .45) / .13) ** 2); col = np.clip(s0 * sh * (.75 + .5 * (xx / W))[..., None], 0, 1)
        out[..., :3] = out[..., :3] * (1 - m) + col * m; out[..., 3:] = np.maximum(out[..., 3:], m)
    m = full[..., None]; out[..., :3] = out[..., :3] * (1 - m) + f * m; out[..., 3:] = np.maximum(out[..., 3:], m)
    return Image.fromarray((out.clip(0, 1) * 255).astype("u1"), "RGBA")


if __name__ == "__main__":
    T = (os.environ.get("T") or "ATL BOS CHI CHO CLE DEN DET GSW HOU IND LAC MEM MIA MIL MIN NOP NYK OKC ORL PHI SAC SAS TOR WAS").split()
    s = Image.new("RGB", (1680, 1120), (60, 64, 72))
    for i, t in enumerate(T):
        a = medal(mark(t, 520)); a.thumbnail((270, 270)); s.paste(a, (i % 6 * 280 + 5, i // 6 * 280 + 5), a)
    s.save("/tmp/a/s.jpg", quality=88)
