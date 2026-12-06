# FOX's college bug chrome (2025-26 look), drawn to Alex's Michigan at
# Illinois recording (12-06; project files college/score-bugs/refs/
# fox-michigan-illinois/f019.png, 1920 x 1084). Units: frame px from
# (112, 928); the bug 1697 x 130. The plate: the black strip under the bar,
# the chrome ends, the clock's white box. Also fox-texture.png, the bar's
# woven pattern (grey, laid over each team's panel with "overlay"), folded
# from the frame's own Michigan panel; and the FOX COLLEGE HOOPS mark.
import io, os
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
REF = '/mnt/project-files/college/score-bugs/refs/fox-michigan-illinois/f019.png'
S = 2
W, H = 1697, 130
OX, OY = 112, 928
rgb = np.asarray(Image.open(REF).convert('RGB')).astype(float)

# The weave: one cell 15.5 x 9.3 px, folded (averaged) out of a plain stretch
# of Michigan's panel, as brightness about its mean.
TX, TY = 15.5, 9.3
NB = (32, 20)
a = rgb[938:1020, 588:652].mean(axis=2)
m = a / a.mean() - 1
acc = np.zeros(NB[::-1]); cnt = np.zeros(NB[::-1])
for yy in range(m.shape[0]):
    for xx in range(m.shape[1]):
        i = int(((588 + xx) % TX) / TX * NB[0]); j = int(((938 + yy) % TY) / TY * NB[1])
        acc[j, i] += m[yy, xx]; cnt[j, i] += 1
tile = acc / np.maximum(cnt, 1)
tile /= np.abs(tile).max()

def weave(w, h, x0, y0, scale):
    # The pattern over w x h px (at `scale` px a unit), its cells where the
    # frame has them (x0, y0: the frame px of its corner).
    ys, xs = np.mgrid[0:h, 0:w]
    fx = (x0 + xs / scale) % TX / TX * NB[0]; fy = (y0 + ys / scale) % TY / TY * NB[1]
    i0 = np.floor(fx).astype(int) % NB[0]; j0 = np.floor(fy).astype(int) % NB[1]
    i1 = (i0 + 1) % NB[0]; j1 = (j0 + 1) % NB[1]
    tx = fx - np.floor(fx); ty = fy - np.floor(fy)
    return (tile[j0, i0] * (1 - tx) * (1 - ty) + tile[j0, i1] * tx * (1 - ty)
            + tile[j1, i0] * (1 - tx) * ty + tile[j1, i1] * tx * ty)

# The texture for a panel: 713 x 89 units (x 121-834, y 935-1024).
tw, th = 713, 89
g = 0.5 + 0.28 * weave(tw * S, th * S, 121, 935, S)
Image.fromarray((g * 255).clip(0, 255).astype(np.uint8), 'L').convert('RGB').save(os.path.join(HERE, 'fox-texture.png'))

img = np.zeros((H * S, W * S, 4), float)
def U(x): return int(round((x - OX) * S))
def V(y): return int(round((y - OY) * S))
# The strip under the bar.
img[V(1030):V(1057.5), U(121):U(1800)] = (2, 3, 12, 255)
# The chrome ends: white over their top half, dark at the middle going
# lighter to the foot, their sides a little darker.
ys = np.arange(V(930), V(1029.5))
yf = OY + ys / S
prof = np.interp(yf, [930, 931, 981.5, 982.5, 986, 992, 1001, 1013, 1025, 1027.5, 1029.5],
                 [200, 252, 244, 110, 82, 66, 112, 163, 193, 170, 115])
side = np.interp(np.arange(0, 9 * S) / S, [0, 1, 2, 6, 7.5, 8.5], [0.69, 0.9, 1, 0.98, 0.95, 0.5])
for x0 in (112, 1800):
    blk = prof[:, None] * side[None, :]
    img[V(930):V(1029.5), U(x0):U(x0) + 9 * S, :3] = blk[..., None]
    img[V(930):V(1029.5), U(x0):U(x0) + 9 * S, 3] = 255
# The clock's box: navy bands top and bottom, white between, its foot half
# a shade grey, the weave faint in it.
NAVY = np.array([30, 44, 71])
img[V(930):V(1029.5), U(834):U(1086), :3] = NAVY; img[V(930):V(1029.5), U(834):U(1086), 3] = 255
bh, bw = V(1024) - V(935), U(1086) - U(834)
yy = OY + (V(935) + np.arange(bh)) / S
base = np.interp(yy, [935, 936, 980.5, 981.5, 1021, 1023.5], [150, 246, 244, 221, 220, 205])
wv = weave(bw, bh, 834, 935, S)
box = base[:, None] + 4.5 * wv
img[V(935):V(1024), U(834):U(1086), :3] = box[..., None]
img[V(935):V(1024), U(834):U(1086), 2] += 2

out = Image.fromarray(img.clip(0, 255).astype(np.uint8), 'RGBA')
out.save(os.path.join(HERE, 'fox-plate.png'))
buf = io.BytesIO(); out.save(buf, 'WEBP', quality=92, method=6)
open(os.path.join(HERE, 'fox-plate.webp'), 'wb').write(buf.getvalue())
tex = Image.open(os.path.join(HERE, 'fox-texture.png'))
buf2 = io.BytesIO(); tex.save(buf2, 'WEBP', quality=90, method=6)
open(os.path.join(HERE, 'fox-texture.webp'), 'wb').write(buf2.getvalue())
print('plate', len(buf.getvalue()), 'texture', len(buf2.getvalue()))
