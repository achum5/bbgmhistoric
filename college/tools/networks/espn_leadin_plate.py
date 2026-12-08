# The ESPN college lead-in's matchup bar (Alex 12-08, ESPN's Baylor-Texas
# San Antonio Hoops Showdown open; SEC Network's William & Mary at Ole Miss):
# the bar itself, from 46 frames of it held (averaged; project files
# college/lead-in/espn-family/refs/espn-matchup-avg.png), with what changes
# taken out of it - the lettering, the logos and their reflections, the
# network's mark - and its glow split off for each team's color, as the
# score bug's is (espn_glow.py): p = n (1 - k) + G k, G Baylor's ESPN color
# lit (c / max c) on the left, Texas's on the right.
#   espn-li-glow.webp: the bar without the glow (n), k cut out of it
#     (alpha 1 - k), over the two teams' boxes in the bar (espn_leadin.py);
# each twice: with the title row (-t) and without it (the title row's 21
# rows out, as SEC Network's bar has it).
# Units: the frame's px x 2, from (164, 599).
#   python3 espn_leadin_plate.py <refs/espn-matchup-avg.png> [out dir]
import io, sys
import numpy as np
from PIL import Image
from scipy.sparse import lil_matrix
from scipy.sparse.linalg import spsolve
REF = sys.argv[1]
import os
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.dirname(os.path.abspath(__file__))
X0, Y0, X1, Y1 = 164, 599, 1212, 760
full = np.asarray(Image.open(REF).convert('RGB')).astype(float)
im = full[Y0:Y1, X0:X1].copy()
H, W = im.shape[:2]
fx = lambda x: x - X0
fy = lambda y: y - Y0

# WHAT CHANGES, taken out: boxes (frame px) and what's in them that isn't the bar.
mask = np.zeros((H, W), bool)
def box(x0, y0, x1, y1):
    m = np.zeros((H, W), bool); m[fy(y0):fy(y1) + 1, fx(x0):fx(x1) + 1] = True; return m
lum = im.min(2)
# lettering: white, and its dark shadow a px or two round it
def grow(m, n):
    out = m.copy()
    for _ in range(n):
        o = out.copy()
        o[1:] |= out[:-1]; o[:-1] |= out[1:]; o[:, 1:] |= out[:, :-1]; o[:, :-1] |= out[:, 1:]
        out = o
    return out
# (their boxes whole: each has a soft dark shadow well round it)
mask |= box(510, 611, 866, 632)               # the title
mask |= box(390, 652, 584, 718)               # away name, record
mask |= box(794, 652, 972, 718)               # home rank, name, record
mask |= box(516, 736, 862, 752)               # the strip's lettering
# the network's mark: the middle, between the panels' rims
mask |= box(604, 633, 773, 727)
# the logos (and reflections, and the glint under the longhorn)
mask |= box(188, 644, 266, 721)
mask |= box(1102, 652, 1203, 714)
LINES = (fy(721), fy(735))                     # the two lines under the panels
mask |= box(186, 721, 270, 734) | box(1116, 721, 1204, 734)

# filled in smooth (Laplace), across the lines only along them
def fill(img, m):
    out = img.copy()
    ys, xs = np.where(m)
    idx = -np.ones((H, W), int); idx[ys, xs] = np.arange(len(ys))
    A = lil_matrix((len(ys), len(ys)))
    b = np.zeros((len(ys), 3))
    for i, (y, x) in enumerate(zip(ys, xs)):
        along = LINES[0] <= y <= LINES[1]
        wv = 0.002 if along else 1.0
        tot = 0
        for dy, dx, w in ((-1, 0, wv), (1, 0, wv), (0, -1, 1.0), (0, 1, 1.0)):
            yy, xx = y + dy, x + dx
            if not (0 <= yy < H and 0 <= xx < W):
                continue
            tot += w
            if m[yy, xx]:
                A[i, idx[yy, xx]] = -w
            else:
                b[i] += w * img[yy, xx]
        A[i, i] = tot
    A = A.tocsr()
    for c in range(3):
        out[ys, xs, c] = spsolve(A, b[:, c])
    return out
clean = fill(im, mask)

# Its shape: square but for the top right corner (24 frame px round).
def shape(h, scale=2, ss=4):
    hh, ww = h * scale * ss, W * scale * ss
    yy, xx = np.mgrid[0:hh, 0:ww] / (scale * ss) + 0.5 / (scale * ss)
    a = (xx >= 0.5) & (xx <= W - 0.5) & (yy >= 0.5) & (yy <= h)
    R = 24; cx, cy = W - 0.5 - R, 0.5 + R
    corner = (xx > cx) & (yy < cy)
    a &= ~corner | ((xx - cx) ** 2 + (yy - cy) ** 2 <= R * R)
    return a.reshape(h * scale, ss, W * scale, ss).mean((1, 3))

# Without the title row: its rows 612-632 out; the corner's arc kept (rows
# 612-623 at its end, over what comes up under them).
def untitled(img):
    top, bot = img[:fy(612)], img[fy(633):]
    out = np.concatenate([top, bot]).copy()
    c0 = fx(1182)
    arc = img[fy(612):fy(624), c0:]
    under = out[fy(612):fy(624), c0:]
    out[fy(612):fy(624), c0:] = np.maximum(arc, under)
    return out

def lit(c):
    c = np.array([int(c[i:i + 2], 16) for i in (0, 2, 4)]) / 255
    return c / c.max()
MID = W / 2
def split(img):
    rgb = img / 255
    h = rgb.shape[0]
    k = np.zeros((h, W)); n = np.zeros((h, W))
    for g, xs in ((lit('154734'), slice(0, int(MID))), (lit('af5c37'), slice(int(MID), W))):
        p = rgb[:, xs]
        sol = p @ np.linalg.pinv(np.stack([np.ones(3), g], 1)).T
        kk = np.clip(sol[..., 1], 0, 1)
        u = np.clip((p - kk[..., None] * g).mean(2), 0, None)
        kk = np.minimum(kk, np.clip(1 - u, 0, 1))
        kk[kk < 0.035] = 0                  # the frame's noise
        nn = ((p - kk[..., None] * g) / np.maximum(1 - kk[..., None], 1e-3)).mean(2)
        k[:, xs] = kk; n[:, xs] = np.clip(nn, 0, 1)
    return n, k

def up(a):
    # x2, smooth
    im = Image.fromarray(np.clip(a, 0, 255).round().astype(np.uint8))
    return np.asarray(im.resize((im.width * 2, im.height * 2), Image.LANCZOS)).astype(float)

def webp(arr, name):
    buf = io.BytesIO()
    Image.fromarray(arr).save(buf, 'WEBP', quality=92, method=6)
    open(f'{OUT}/{name}', 'wb').write(buf.getvalue())
    print(name, arr.shape, len(buf.getvalue()))

for tag, img in (('-t', clean), ('', untitled(clean))):
    h = img.shape[0]
    n, k = split(img)
    n2 = up(n * 255); k2 = up(k * 255) / 255
    a = shape(h)
    gray = np.clip(n2, 0, 255).round().astype(np.uint8)[..., 0] if n2.ndim == 3 else np.clip(n2, 0, 255).round().astype(np.uint8)
    A = (a * 255).round().astype(np.uint8)
    webp(np.dstack([gray, gray, gray, (a * (1 - np.clip(k2, 0, 1)) * 255).round().astype(np.uint8)]), f'espn-li-glow{tag}.webp')
    # the check (with a third argument): as it was, team colors back in
    if tag == '-t' and len(sys.argv) > 3:
        G = np.zeros((h * 2, W * 2, 3))
        G[:, :W] = lit('154734') * 255; G[:, W:] = lit('af5c37') * 255
        kk = np.clip(k2, 0, 1)[..., None]
        back = gray[..., None] * (1 - kk) + G * kk
        Image.fromarray(np.clip(back, 0, 255).round().astype(np.uint8)).save(f'{OUT}/check-back.png')
        Image.fromarray(np.clip(img, 0, 255).round().astype(np.uint8)).save(f'{OUT}/check-clean.png')
