# The 2022 BIG EAST tournament logo (Alex's screenshot of the official art,
# ~40 px/ft once fitted) as the floor paints it: navy, red, the Garden in
# light blue-gray; the logo's white is the wood (left clear) except the red
# banner's letters and keyline (white). Fitted on its navy disc = the
# floor's, r 10 ft at center court. Writes center22.png (RGBA, 40 px/ft,
# x 30..64, y 8..40 on the court).
import sys, os, numpy as np, cv2
ART = os.environ.get('BE22_ART', '/tmp/be/art')
src = cv2.imread(f'{ART}/be22-logo-shot.png').astype(np.float32)
CX, CY, R = 608.0, 741.7, 402.8                 # the disc in the screenshot
F = 40
x0, y0, x1, y1 = 30, 8, 64, 40
def bgr(r, g, b): return (b, g, r)
NAVY = bgr(28, 40, 96); RED = bgr(222, 46, 56); GARDEN = bgr(182, 196, 208); WHITE = (246, 246, 246)
# logo px -> court ft
s = R / 10.0
W, H = int((x1 - x0) * F), int((y1 - y0) * F)
xs = x0 + (np.arange(W) + 0.5) / F; ys = y0 + (np.arange(H) + 0.5) / F
XX, YY = np.meshgrid(xs, ys)
mu = (CX + (XX - 47) * s).astype(np.float32); mv = (CY + (YY - 25) * s).astype(np.float32)
img = cv2.remap(src, mu, mv, cv2.INTER_CUBIC, borderValue=(255, 255, 255))
u, v = mu, mv
# where the logo is (keeps the viewer's buttons out)
inside = (np.hypot(u - CX, v - CY) <= R + 6) | ((u > 430) & (u < 790) & (v > 1030) & (v < 1232)) | ((v > 630) & (v < 865) & (u > 70) & (u < 1120)) | (np.hypot(u - 608, v - 420) <= 232)
# unmix: white / navy / red (+ gray inside the Garden)
P3 = np.array([[255, 255, 255], [119, 65, 38], [64, 54, 207]], np.float32)       # BGR
P4 = np.vstack([P3, [[187, 182, 180]]])
def unmix(P, pix):
    A = np.vstack([P.T, np.ones((1, len(P))) * 255])
    b = np.concatenate([pix, np.full((pix.shape[0], 1), 255, np.float32)], 1)
    w = np.clip(b @ np.linalg.pinv(A).T, 0, 1)
    return w / np.maximum(w.sum(1, keepdims=True), 1e-6)
pix = img.reshape(-1, 3)
garden = ((u > 350) & (u < 875) & (v > 515) & (v < 640)).reshape(-1)
w = np.zeros((pix.shape[0], 4), np.float32)
w[~garden, :3] = unmix(P3, pix[~garden])
w[garden] = unmix(P4, pix[garden])
w = w.reshape(H, W, 4)
w[~inside] = [1, 0, 0, 0]
# the banner: red with white letters and a white keyline
red = (w[..., 2] > 0.5).astype(np.uint8)
banner = ((v > 425) & (v < 540) & (u > 330) & (u < 890))
redb = red * banner
key = cv2.dilate(redb, np.ones((7, 7), np.uint8))
hull = np.zeros_like(redb)
cs, _ = cv2.findContours(redb, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
for c in cs:
    if cv2.contourArea(c) > 2000: cv2.drawContours(hull, [cv2.convexHull(c)], -1, 1, -1)
white_keep = ((cv2.dilate(hull, np.ones((7, 7), np.uint8)) > 0) & banner).astype(np.float32)
cols = np.array([WHITE, NAVY, RED, GARDEN], np.float32)
rgb = (w[..., 1:, None] * cols[None, None, 1:]).sum(2) + (w[..., 0] * white_keep)[..., None] * cols[0]
alpha = 1 - w[..., 0] * (1 - white_keep)
out = np.dstack([np.clip(rgb / np.maximum(alpha[..., None], 1e-3), 0, 255), np.clip(alpha * 255, 0, 255)]).astype(np.uint8)
cv2.imwrite(sys.argv[1] if len(sys.argv) > 1 else f'{ART}/center22.png', out)
print('ok', out.shape)
