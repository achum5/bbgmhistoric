# CBS's college bug chrome (2025-26 look), drawn to Alex's Louisville at
# Ball State frame (12-06; project files college/score-bugs/refs/
# cbs-2025-louisville-ballst.png, 1080 x 607). Units: frame px x 2.5 from
# (80, 516); the bug 2275 x 103. The team panels are pieces (their colors),
# so the plate is the dark frame, the CBS eye, the clock section and the
# shot clock's box. Also writes the eye on its square as the network's logo.
import io, os
import numpy as np
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
S = 2                      # drawn at twice the units
W, H = 2275, 103
X = lambda x: (x - 80) * 2.5
Y = lambda y: (y - 516) * 2.5

def vgrad(h, stops):
    # stops: (frame y, grey) -> a column of greys over the bug's height
    ys = np.array([Y(y) * S for y, _ in stops]); vs = np.array([v for _, v in stops], float)
    return np.interp(np.arange(h), ys, vs)

img = np.zeros((H * S, W * S, 4), float)
# The frame: a grey lip along the top, the body #201d1e, black at the foot.
col = vgrad(H * S, [(516, 58), (517.5, 52), (518.6, 34), (519.5, 31), (555, 28), (556, 8), (557, 4)])
img[:, :, 0] = col[:, None]; img[:, :, 1] = (col - 3)[:, None]; img[:, :, 2] = (col - 2)[:, None]; img[:, :, 3] = 255
# The clock section, lighter at the top.
x0, x1 = int(X(805) * S), int(X(986.5) * S)
cs = vgrad(H * S, [(516, 56), (518, 52), (522, 47), (530, 40), (540, 29), (550, 19), (554, 12), (556, 6), (557, 4)])
img[:, x0:x1, :3] = cs[:, None, None]
# The shot clock's box: flat, its edges a little lighter.
sx0, sx1, sy0, sy1 = int(X(948.5) * S), int(X(984.5) * S), int(Y(519) * S), int(Y(555.5) * S)
img[sy0:sy1, sx0:sx1, :3] = 33
e = int(2.5 * S)
img[sy0:sy0 + e, sx0:sx1, :3] = 62
img[sy0:sy1, sx0:sx0 + e, :3] = 46
img[sy0:sy1, sx1 - e:sx1, :3] = 54
# The line between the period and the clock, fading at its ends.
lx0, lx1 = int(X(862.6) * S), int(X(864.1) * S)
ly = np.arange(H * S)
fade = np.clip(1 - np.abs((ly - Y(537.5) * S) / ((Y(552.5) - Y(522.5)) * S / 2)), 0, 1) ** 0.6
img[:, lx0:lx1, :3] = (cs * (1 - 0.8 * fade) + 175 * 0.8 * fade)[:, None, None]
# The eye's square.
ex0, ex1, ey0, ey1 = int(X(82) * S), int(X(120) * S), int(Y(518.6) * S), int(Y(555.6) * S)
img[ey0:ey1, ex0:ex1, :3] = (32, 28, 30)
img[ey0:ey1, ex0:ex0 + int(2.5 * S), :3] = (56, 55, 50)

def eye(size, cx, cy):
    # The CBS eye: a white disk, a black almond across it, a white pupil
    # (drawn 4x, then down).
    k = 4
    m = Image.new('L', (size * k, size * k), 0)
    d = ImageDraw.Draw(m)
    R, hh, pr = 12.1 * 2.5 * S * k, 7.0 * 2.5 * S * k, 6.2 * 2.5 * S * k
    c = (cx * k, cy * k)
    d.ellipse((c[0] - R, c[1] - R, c[0] + R, c[1] + R), fill=255)
    Ra = (R * R + hh * hh) / (2 * hh)
    a = Image.new('L', m.size, 0); da = ImageDraw.Draw(a)
    da.ellipse((c[0] - Ra, c[1] + (Ra - hh) - Ra, c[0] + Ra, c[1] + (Ra - hh) + Ra), fill=255)
    b = Image.new('L', m.size, 0); db = ImageDraw.Draw(b)
    db.ellipse((c[0] - Ra, c[1] - (Ra - hh) - Ra, c[0] + Ra, c[1] - (Ra - hh) + Ra), fill=255)
    almond = np.minimum(np.asarray(a), np.asarray(b))
    mm = np.asarray(m).astype(float)
    mm[almond > 0] = 0
    p = Image.new('L', m.size, 0); dp = ImageDraw.Draw(p)
    dp.ellipse((c[0] - pr, c[1] - pr, c[0] + pr, c[1] + pr), fill=255)
    mm = np.maximum(mm, np.asarray(p))
    return np.asarray(Image.fromarray(mm.astype(np.uint8)).resize((size, size), Image.LANCZOS)).astype(float) / 255

ecx, ecy = X(101) * S, Y(536.5) * S
box = int(32 * 2.5 * S)
bx0, by0 = int(ecx - box / 2), int(ecy - box / 2)
a = eye(box, ecx - bx0, ecy - by0)
reg = img[by0:by0 + box, bx0:bx0 + box, :3]
img[by0:by0 + box, bx0:bx0 + box, :3] = reg * (1 - a[..., None]) + 255 * a[..., None]

# Rounded off a touch at the corners (the frame's are square on TV, but its
# lip is soft).
out = Image.fromarray(img.clip(0, 255).astype(np.uint8), 'RGBA')
out.save(os.path.join(HERE, 'cbs-plate.png'))
buf = io.BytesIO(); out.save(buf, 'WEBP', quality=92, method=6)
open(os.path.join(HERE, 'cbs-plate.webp'), 'wb').write(buf.getvalue())
print('plate', len(buf.getvalue()))

# The network's logo: the eye on its square, as the plate has it.
sq = out.crop((ex0, ey0, ex1, ey1)).convert('RGB')
side = max(sq.size)
logo = Image.new('RGB', (side, side), (32, 28, 30))
logo.paste(sq, ((side - sq.size[0]) // 2, (side - sq.size[1]) // 2))
logo.resize((256, 256), Image.LANCZOS).save(os.path.join(HERE, 'cbs-logo.png'))
