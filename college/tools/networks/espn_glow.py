# The ESPN college bug's glow in each team's color (Alex 12-07: "colors not
# coming through" - the plate had Duke and Florida's blue in it). The bar's
# ends, its rim, the line under each name and the clock's halo glow in the
# team's color: ESPN's own (networks.csv's espn colors, see espn.py's
# teamColors), at full brightness - MSU-Duke (Champions Classic, ESPN 1080p)
# matches c / max(c) to a few units, dark green 173f35 lit to 5dffd6.
#
# espn-plate.webp (espn_cut.py, Duke at Florida) split, pixel by pixel, into
# a gray bar and how much of the glow color is over it: p = n (1 - k) + G k,
# G Duke's 00539b lit on the left half, Florida's 0021a5 on the right.
#   espn-base.webp: the bar without the glow (the bug's picture);
#   espn-glow.webp: the bar's rows, n with k cut out of it (alpha 1 - k), laid
#     over two boxes of the teams' glow colors (espn.py).
import io
import numpy as np
from PIL import Image
im = np.asarray(Image.open('espn-plate.webp').convert('RGBA')).astype(float)
rgb = im[..., :3] / 255
a = im[..., 3]
H, W = a.shape
MID = 1152
TOP = 70            # the bar's rows, from just above its rim
def lit(c):
    c = np.array([int(c[i:i + 2], 16) for i in (0, 2, 4)]) / 255
    return c / c.max()
k = np.zeros((H, W))
n = np.zeros((H, W))
for g, xs in ((lit('00539b'), slice(0, MID)), (lit('0021a5'), slice(MID, W))):
    p = rgb[:, xs]
    # least squares on (gray, glow) per pixel
    sol = p @ np.linalg.pinv(np.stack([np.ones(3), g], 1)).T
    kk = np.clip(sol[..., 1], 0, 1)
    # (a gray that fits in 0-1 under it)
    u = np.clip((p - kk[..., None] * g).mean(2), 0, None)
    kk = np.minimum(kk, np.clip(1 - u, 0, 1))
    nn = ((p - kk[..., None] * g) / np.maximum(1 - kk[..., None], 1e-3)).mean(2)
    k[:, xs] = kk
    n[:, xs] = np.clip(nn, 0, 1)
k[a < 8] = 0
k[k < 0.035] = 0    # the frame's noise
k[:TOP] = 0
gray = (n * 255).round().astype(np.uint8)
base = np.dstack([gray, gray, gray, a.astype(np.uint8)])
glow = np.dstack([gray, gray, gray, (a * (1 - k)).round().astype(np.uint8)])[TOP:]
def webp(arr, name):
    buf = io.BytesIO()
    Image.fromarray(arr).save(buf, 'WEBP', quality=92, method=6)
    open(name, 'wb').write(buf.getvalue())
    print(name, arr.shape, len(buf.getvalue()))
webp(base, 'espn-base.webp')
webp(glow, 'espn-glow.webp')
