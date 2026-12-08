# The ESPN college lead-in's starters bar (Alex 12-08: "here you can also see
# the espn starting 5 graphic to use"): the bar itself, off ESPN's Florida
# starters frame (project files college/lead-in/espn-family/refs/
# espn-starters-florida.jpg, 2295 px across the bar), what changes taken out
# of it - the lettering, the logo, the numbers' tabs, the men in front of its
# top - and its glow split off for the team's color as the matchup bar's is
# (espn_leadin_plate.py): p = n (1 - k) + G k, G Florida's ESPN color lit.
#   espn-st-glow.webp: n, k cut out of it (alpha 1 - k), over the team's
#   box (espn_leadin.py starters()).
# Units: the frame's px, the bar from (0, 203) - stretched to Chicago State's
# frame's (wider(), below).
#   python3 espn_starters_plate.py <refs/espn-starters-florida.jpg> [out dir]
import io, os, sys
import numpy as np
from PIL import Image
from scipy.sparse import lil_matrix
from scipy.sparse.linalg import spsolve
REF = sys.argv[1]
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.dirname(os.path.abspath(__file__))
Y0, Y1 = 203, 423
W = 2297                                      # (the frame cut 2 px short of its right end)
src = np.asarray(Image.open(REF).convert('RGB')).astype(float)[Y0:Y1]
H = src.shape[0]
im = np.zeros((H, W, 3))
im[:, :src.shape[1]] = src
# its right end as its left, the other way round
for i in range(W - src.shape[1] + 6):
    x = W - 1 - i
    w = min(1, (W - src.shape[1] + 6 - i) / 6)
    im[:, x] = im[:, i] * w + im[:, x] * (1 - w) if x < src.shape[1] else im[:, i]
fy = lambda y: y - Y0

mask = np.zeros((H, W), bool)
def box(x0, y0, x1, y1):
    mask[max(0, fy(y0)):fy(y1) + 1, max(0, x0):min(W, x1 + 1)] = True
LEFTS = (529, 890, 1251, 1612, 1973)          # each starter's words
box(20, 253, 200, 371)                         # the logo
box(200, 262, 442, 350)                        # the team, STARTERS
for x in LEFTS:
    r = min(x + 330, 2270)                     # (clear of the bar's end)
    box(x - 7, 256, r, 342)                    # his names
    box(x - 7, 364, r, 401)                    # his class, height
    box(x - 7, 204, x + 100, 252)              # his number's tab
# the men in front of its top (rows 204-233, and their blur under it):
# what isn't the bar's
STRIP = (fy(203), fy(240))
clean = np.r_[440:480, 800:870, 1160:1240, 1530:1600, 1880:1960]
prof = np.median(im[STRIP[0]:STRIP[1] + 1, clean], axis=1)
dev = np.abs(im[STRIP[0]:STRIP[1] + 1] - prof[:, None]).max(2)
men = dev > 28
men[:, :500] = False
grown = men.copy()
for _ in range(4):
    g = grown.copy(); g[:, 1:] |= grown[:, :-1]; g[:, :-1] |= grown[:, 1:]; g[1:] |= grown[:-1]; grown = g
mask[STRIP[0]:STRIP[1] + 1] |= grown
mask[:, W - 3:] &= False

def fill(img, m):
    out = img.copy()
    ys, xs = np.where(m)
    idx = -np.ones((H, W), int); idx[ys, xs] = np.arange(len(ys))
    A = lil_matrix((len(ys), len(ys))); b = np.zeros((len(ys), 3))
    for i, (y, x) in enumerate(zip(ys, xs)):
        wv = 0.002 if STRIP[0] <= y <= STRIP[1] else 1.0   # (the top: along its rows)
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
clean_im = fill(im, mask)

# Laid out as Chicago State's (Alex's frame, the whole picture): its columns
# as Florida's, 361 apart, but the bar wider - 18 more before the panel, 6
# more in the first man's column, 74 more in the last's (each a stretch of
# the bar with nothing in it). 2395 across.
def wider(a):
    parts, at = [], 0
    for x, n in ((460, 18), (800, 6), (2240, 74)):
        parts += [a[:, at:x], np.repeat(a[:, x:x + 1], n, axis=1)]
        at = x
    return np.concatenate(parts + [a[:, at:]], axis=1)
clean_im = wider(clean_im)
W = clean_im.shape[1]

# Its shape: square but for its top right corner (26 px round); its top at 204.
TOP = fy(204)
def shape(ss=4):
    hh, ww = H * ss, W * ss
    yy, xx = np.mgrid[0:hh, 0:ww] / ss + 0.5 / ss
    a = (xx >= 0) & (xx <= W) & (yy >= TOP) & (yy <= fy(421.5))
    R = 26; cx, cy = W - R, TOP + R
    corner = (xx > cx) & (yy < cy)
    a &= ~corner | ((xx - cx) ** 2 + (yy - cy) ** 2 <= R * R)
    return a.reshape(H, ss, W, ss).mean((1, 3))

def lit(c):
    c = np.array([int(c[i:i + 2], 16) for i in (0, 2, 4)]) / 255
    return c / c.max()
def split(img):
    p = img / 255
    g = lit('0021a5')
    sol = p @ np.linalg.pinv(np.stack([np.ones(3), g], 1)).T
    k = np.clip(sol[..., 1], 0, 1)
    u = np.clip((p - k[..., None] * g).mean(2), 0, None)
    k = np.minimum(k, np.clip(1 - u, 0, 1))
    k[k < 0.035] = 0
    n = ((p - k[..., None] * g) / np.maximum(1 - k[..., None], 1e-3)).mean(2)
    return np.clip(n, 0, 1), k

n, k = split(clean_im)
a = shape()
rgba = np.zeros((H, W, 4), np.uint8)
rgba[..., :3] = np.clip(n * 255, 0, 255).round().astype(np.uint8)[..., None]
rgba[..., 3] = np.clip(a * (1 - k) * 255, 0, 255).round().astype(np.uint8)
buf = io.BytesIO()
Image.fromarray(rgba).save(buf, 'WEBP', quality=92, method=6)
open(f'{OUT}/espn-st-glow.webp', 'wb').write(buf.getvalue())
print('espn-st-glow.webp', rgba.shape, len(buf.getvalue()))
# (to look at: the bar cleaned, the frame's own color)
Image.fromarray(np.clip(clean_im, 0, 255).astype(np.uint8)).save('/tmp/li2/st/clean.png')
Image.fromarray((mask * 255).astype(np.uint8)).save('/tmp/li2/st/mask.png')
