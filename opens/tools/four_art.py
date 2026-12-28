# The titles of Dallas's, Phoenix's, Portland's and Utah's own broadcasts,
# their art (see four.py): each as its broadcast opened in December 2026
# (project files threads/lead-ins-1228/watched.md).
#   py four_art.py [part ...]
import math, sys
from glow import *
from medal import LOGOS, biggest, hexa, medal
from olib import *

R = np.random.default_rng(7)
open_logo = lambda t, k: (lambda im: im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS))(Image.open(f"{LOGOS}/{t}.png").convert("RGBA"))


def pic(a, name, q=80):
    """Light added up, brought into a picture's range."""
    keep(Image.fromarray(((1 - np.exp(-np.clip(a, 0, None) * 1.35)) * 255).clip(0, 255).astype("u1")), name, q)


def brushed(w, h, seed=3, dark=.34, light=.86, k=60):
    r = np.random.default_rng(seed); n = gaussian_filter(r.standard_normal((h, w)), (.6, k)); n /= n.std()
    y = np.linspace(0, 1, h)[:, None]
    return np.clip(dark + (light - dark) * (.5 + .5 * np.cos((y * 1.7 - .2) * math.tau)) + n * .035, 0, 1)


def dal():
    # the horse's head: cut out of the mark, all steel
    im = open_logo("DAL", 3); a = np.asarray(im).astype("f4") / 255; h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]; d = np.hypot(xx - .515 * w, yy - .342 * h) / w
    a = a.copy(); a[..., 3] *= np.clip((.262 - d) * w, 0, 1); S = round(.262 * w); cx, cy = round(.515 * w), round(.342 * h)
    a = a[max(0, cy - S):cy + S, cx - S:cx + S]; lum = a[..., :3].mean(-1); st = brushed(a.shape[1], a.shape[0], 5, .5, .95)
    blue = np.clip((a[..., 2] - a[..., 0]) * 2.2, 0, 1)
    g = (st * (.22 + .95 * lum))[..., None] * np.array([.93, .98, 1.06], "f4"); g = g * (1 - blue[..., None]) + (hexa("#0a55b8") * (.35 + .75 * st[..., None])) * blue[..., None]
    a[..., :3] = g.clip(0, 1); im = Image.fromarray((a * 255).clip(0, 255).astype("u1"), "RGBA"); im.thumbnail((560, 560), Image.LANCZOS)
    keep(medal(im, 26, side="#46505c", rim="#dfe6ee", rimw=9), "dal-horse", 84)
    # royal blue, a floor of light tubes under it
    L = Light(); y, x = np.mgrid[0:720, 0:1280].astype("f4")
    L.a += (np.array([.02, .14, .42]) * (np.exp(-(((x - 640) / 620) ** 2 + ((y - 300) / 380) ** 2)) * 1.5 + .12)[..., None]).astype("f4")
    L.lines([[(640 + (k - 6) * 60, 430), (640 + (k - 6) * 330, 720)] for k in range(13)], (.10, .42, 1), 2.2)
    L.lines([[(0, 430 + 290 * (j / 7) ** 1.8), (1280, 430 + 290 * (j / 7) ** 1.8)] for j in range(8)], (.08, .36, .95), 1.6)
    L.lines([[(-60 + k * 210, 720), (180 + k * 210, 0)] for k in range(-1, 7)], (.25, .6, 1), 1.4, gain=.32)
    pic(L.a, "dal-set")
    st = brushed(1280, 720, 9, .16, .5, 90); keep(Image.fromarray((np.stack([st * .9, st * .97, st * 1.08], -1) * 255).clip(0, 255).astype("u1")), "dal-steel", 72)
    lettering = "background:linear-gradient(180deg,#fdfeff 0%,#b9c3cd 42%,#75808c 50%,#d9e0e7 56%,#f7f9fb 78%,#8d97a2 100%);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 2px 0 #56606b) drop-shadow(0 5px 0 #2b3440) drop-shadow(0 14px 16px rgba(0,0,0,.55))"
    draw([("dal-tv", 900, 230, face("X", "Outfit:wght@900"), f"<div style='position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font:172px X;letter-spacing:6px;white-space:nowrap'><span style='{lettering}'>MAVS TV</span></div>", dict(clear=1)),
          ("dal-word", 1500, 420, face("Y", "Saira Extra Condensed:wght@900"), "<div style='position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font:400px Y;transform:skewX(-10deg);letter-spacing:-4px;-webkit-mask:repeating-linear-gradient(168deg,#000 0 62px,transparent 62px 66px)'>" + "".join(f"<span style='color:{'#1f7bff' if c in 'EK' else '#eef3f8'};text-shadow:0 0 26px {'rgba(31,123,255,.8)' if c in 'EK' else 'rgba(200,220,255,.3)'}'>{c}</span>" for c in "MAVERICKS") + "</div>", dict(clear=1))])


def pho():
    # downtown at dusk, its edges lit purple and orange, a plaza in front
    L = Light(); y, x = np.mgrid[0:720, 0:1280].astype("f4"); t = np.clip(y / 470, 0, 1)[..., None]
    L.a += ((1 - t) * np.array([.05, .02, .17]) + t ** 2.2 * np.array([.95, .27, .10])) * (y < 470)[..., None]
    r = np.random.default_rng(11); hz = 470
    for far, n, col in ((1, 26, (.07, .03, .13)), (0, 15, (.022, .012, .05))):
        for k in range(n):
            u = (k + r.uniform(-.2, .2)) / (n - 1); mid = abs(u - .5) * 2; w_ = r.uniform(30, 62) if far else r.uniform(66, 128); hh = (r.uniform(60, 170) if far else r.uniform(90, 200) + mid ** 1.6 * 330); cx = u * 1280
            if not far and mid < .2: continue
            x0, x1, y0 = int(max(0, cx - w_ / 2)), int(min(1280, cx + w_ / 2)), int(max(-10, hz - hh))
            if x1 - x0 < 6: continue
            L.a[max(0, y0):hz + (0 if far else 40), x0:x1] = np.array(col, "f4")
            if not far:
                ww = (r.random((60, 14)) > .66) * r.uniform(.12, .5, (60, 14)); Y, X = np.arange(max(0, y0), hz + 40), np.arange(x0, x1)
                g = ww[(Y // 9) % 60][:, (X // 9) % 14] * ((Y % 9 < 5)[:, None] * (X % 9 < 6)[None]); L.a[Y[0]:Y[-1] + 1, x0:x1] += (g[..., None] * np.array([1, .62, .3])).astype("f4")
                c = (1, .36, .06) if k % 2 else (.55, .16, 1.0); L.lines([[(x0, hz + 40), (x0, y0), (x1, y0), (x1, hz + 40)]], c, 2.2, gain=1.0)
    f = y >= hz + 38; L.a[f] = (np.array([.03, .015, .05]) + np.array([.55, .17, .05]) * np.exp(-((x[f] - 640) / 330) ** 2 - ((y[f] - 560) / 110) ** 2)[:, None])
    L.lines([[(640 + (k - 7) * 74, hz + 38), (640 + (k - 7) * 300, 720)] for k in range(15)], (1, .4, .08), 1.6, gain=.8)
    L.lines([[(0, hz + 38 + 212 * (j / 6) ** 1.9), (1280, hz + 38 + 212 * (j / 6) ** 1.9)] for j in range(1, 7)], (.6, .2, 1), 1.5, gain=.8)
    pic(L.a, "pho-town", 82)
    im = open_logo("PHO", 1.3); im.thumbnail((620, 640), Image.LANCZOS); keep(medal(im, 26, side="#ff8a2a", rim="#ffd2a0", rimw=5), "pho-logo", 84)
    s = open_logo("PHO", 2); a = np.asarray(s).astype("f4") / 255; h, w = a.shape[:2]; yy, xx = np.mgrid[0:h, 0:w]; d = np.hypot(xx - .615 * w, yy - .315 * h) / w
    a = a.copy(); a[..., 3] *= np.clip((.150 - d) * w, 0, 1); S = round(.150 * w); cx, cy = round(.615 * w), round(.315 * h); a = a[cy - S:cy + S, cx - S:cx + S]
    yy, xx = np.mgrid[-1:1:a.shape[0] * 1j, -1:1:a.shape[1] * 1j]; sh = np.clip(1.15 - .75 * np.hypot(xx + .35, yy + .4), .25, 1.2); a[..., :3] = (a[..., :3] * sh[..., None]).clip(0, 1)
    keep(Image.fromarray((a * 255).astype("u1"), "RGBA").resize((300, 300), Image.LANCZOS), "pho-ball", 84)


def por():
    im = open_logo("POR", 1).crop((95, 0, 225, 138)).resize((1040, 1104), Image.LANCZOS); a = np.asarray(im).astype("f4") / 255; a = gaussian_filter(a, (3.2, 3.2, 0))
    red = np.clip((a[..., 0] - a[..., 1] - .32) * 7, 0, 1) * a[..., 3]; lum = a[..., :3].mean(-1)
    # (the white lines between the black ones: not the outline round it all)
    ink = np.clip((.42 - lum) * 9, 0, 1) * a[..., 3]; hull = ~label_outside(np.maximum(ink, red) > .5); white = np.clip((lum - .62) * 6, 0, 1) * gaussian_filter(hull.astype("f4"), 2)
    for name, m, c in (("por-red", red, (1, .07, .10)), ("por-white", white, (.95, .97, 1.0))):
        edge = np.clip(np.hypot(*np.gradient(gaussian_filter(m, 2.2))) * 9, 0, 1)
        t = edge * 1.25 + m * .16 + gaussian_filter(edge, 9) * .9 + gaussian_filter(edge, 34) * .8
        p = np.pad(t, 60)[..., None] * np.array(c, "f4"); o = 1 - np.exp(-p * 1.5); al = (o.max(-1) - .07).clip(0, 1) / .93; rgb = o / np.maximum(al, 1e-3)[..., None]; hot = np.clip(np.pad(edge, 60) - .55, 0, 1)[..., None] * 1.3; rgb = rgb + (1 - rgb) * hot.clip(0, 1)
        q = Image.fromarray((np.dstack([rgb, al]) * 255).clip(0, 255).astype("u1"), "RGBA"); q.thumbnail((720, 760), Image.LANCZOS); keep(q, name, 84)


def label_outside(solid):
    from scipy.ndimage import binary_closing, label
    free = ~binary_closing(np.pad(solid, 40), iterations=16); lab, _ = label(free); return (lab == lab[0, 0])[40:-40, 40:-40]


def uta():
    # cut mountains, one behind another, purple; a slab of rock to the right
    y, x = np.mgrid[0:720, 0:1280].astype("f4"); a = (np.array([.80, .72, .95]) * (1 - y / 900)[..., None]).astype("f4"); r = np.random.default_rng(5); im = Image.fromarray((a * 255).astype("u1")); d = ImageDraw.Draw(im)
    for lay, (base, amp, col) in enumerate(((330, 170, "#a98fd8"), (430, 190, "#7a55bd"), (540, 200, "#4f2a96"), (660, 170, "#2c1263"))):
        xs = np.linspace(-80, 1360, 9 + lay * 2) + r.uniform(-34, 34, 9 + lay * 2); ys = base - np.abs(np.sin(np.arange(len(xs)) * math.pi / 2 + lay)) * amp * r.uniform(.55, 1, len(xs))
        for i in range(len(xs) - 1):
            c = hexa(col); up = ys[i + 1] < ys[i]; k = (1.22 if up else .74) * r.uniform(.92, 1.08); xm = (xs[i] + xs[i + 1]) / 2 + r.uniform(-24, 24)
            q = lambda m: tuple(int(v) for v in (np.clip(c * m, 0, 1) * 255)); d.polygon([(xs[i], ys[i]), (xs[i + 1], ys[i + 1]), (xs[i + 1], 720), (xs[i], 720)], fill=q(k)); d.polygon([(xs[i + 1] if up else xs[i], min(ys[i], ys[i + 1])), (xm, 720), (xs[i] if up else xs[i + 1], max(ys[i], ys[i + 1]))], fill=q(k * (.86 if up else 1.2)))
    keep(im, "uta-range", 78)
    n = sum(np.abs(gaussian_filter(r.standard_normal((900, 520)), s)) * s * k for s, k in ((3, .5), (9, .9), (26, 1.3), (60, 1.2))); gy, gx = np.gradient(gaussian_filter(n, 1.2)); v = np.clip(.50 + (gx * .7 + gy) * 1.6 + r.standard_normal((900, 520)) * .025, .06, 1)
    rgb = (v[..., None] * np.array([.86, .78, .98])).clip(0, 1); m = Image.new("L", (520, 900)); ImageDraw.Draw(m).polygon([(60, 900), (20, 610), (88, 420), (54, 250), (150, 96), (262, 40), (330, 88), (430, 60), (508, 260), (478, 480), (520, 720), (500, 900)], fill=255)
    keep(Image.fromarray(np.dstack([rgb * 255, np.asarray(m)]).astype("u1"), "RGBA"), "uta-rock", 78)
    im = open_logo("UTA", 1.7); al = np.asarray(im)[..., 3] / 255; st = brushed(im.width, im.height, 4, .72, 1.0); im = Image.fromarray((np.dstack([st, st, st * 1.0, al]) * 255).clip(0, 255).astype("u1"), "RGBA")
    keep(medal(im, 26, side="#5b3aa0", rim="#ffffff", rimw=4), "uta-note", 84)


if __name__ == "__main__":
    for k in sys.argv[1:] or ("dal", "pho", "por", "uta"):
        globals()[k]()
