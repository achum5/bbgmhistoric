# Light on black, for the art: lines drawn thin and added up, each with its
# glow (blurred at a quarter size), and what light does in a lens.
import math, random
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter, zoom


class Light:
    def __init__(s, w=1280, h=720):
        s.w, s.h = w, h
        s.a = np.zeros((h, w, 3), "f4")

    def lines(s, ls, col, width=2, glow=((3, .6), (14, .35)), gain=1.0, blur=0):
        # ls: [[(x, y), ...], ...] at 2x for smooth edges
        im = Image.new("L", (s.w * 2, s.h * 2)); d = ImageDraw.Draw(im)
        for i, l in enumerate(ls):
            wd = width[i] if isinstance(width, (list, tuple)) else width
            d.line([(x * 2, y * 2) for x, y in l], fill=255, width=max(1, round(wd * 2)), joint="curve")
        m = np.asarray(im.resize((s.w, s.h), Image.BOX)).astype("f4") / 255
        s.mask(m, col, glow, gain, blur)

    def mask(s, m, col, glow=((3, .6), (14, .35)), gain=1.0, blur=0):
        if blur:
            m = gaussian_filter(m, blur)
        t = m.copy()
        q = np.asarray(Image.fromarray(m).resize((s.w // 4, s.h // 4), Image.BOX))
        for r, k in glow:
            g = gaussian_filter(q, r / 4 + .3)
            t += k * np.asarray(Image.fromarray(g).resize((s.w, s.h), Image.BICUBIC)) * (1 + r / 8)
        s.a += t[..., None] * np.asarray(col, "f4") * gain

    def radial(s, cx, cy, col, r, k=1.0, p=2.0, sx=1, sy=1):
        y, x = np.mgrid[0:s.h, 0:s.w].astype("f4")
        d = np.hypot((x - cx) / sx, (y - cy) / sy) / r
        s.a += (np.exp(-d ** p) * k)[..., None] * np.asarray(col, "f4")

    def img(s, gamma=1.0, vignette=0):
        a = 1 - np.exp(-np.clip(s.a, 0, None) * 1.35)
        if vignette:
            y, x = np.mgrid[-1:1:s.h * 1j, -1:1:s.w * 1j]
            a *= (1 - vignette * np.clip(x * x * .6 + y * y * .7, 0, 1))[..., None].astype("f4")
        return Image.fromarray((np.clip(a, 0, 1) ** gamma * 255).astype("u1"))

    def clear(s):
        # on nothing: as light over whatever it is put on
        a = np.asarray(s.img()).astype("f4") / 255
        al = a.max(-1, keepdims=True)
        return Image.fromarray((np.concatenate([a / np.maximum(al, 1e-3), al], -1) * 255).astype("u1"), "RGBA")


hexc = lambda h: tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
mix = lambda a, b, t: tuple(x + (y - x) * t for x, y in zip(a, b))
