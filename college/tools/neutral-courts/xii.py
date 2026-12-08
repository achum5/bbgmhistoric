# The Big 12 hardwood's XII pattern: rows of "XII" (light gray on gray wood),
# 2 ft (24 in) per XII along the court, rows 1.625 ft (19.5 in) apart with a
# row on the center line; every other row shifted (ODD). Glyph sizes from the
# overhead's median tile.
import numpy as np, cv2
PER = 2.0
ROW = 1.625
GH = 1.225          # glyph height
XW = 0.877          # X: outer width at top/bottom
SW = 0.185          # X stroke, measured across (horizontal)
IW = 0.17           # I bar width
I1, I2 = 0.775, 1.229   # I bar centers after the X center
def polys(xc, yc):
    """polygons (ft) of one XII whose X is centered at (xc, yc)"""
    t, b = yc - GH / 2, yc + GH / 2
    h = XW / 2
    out = [
        [(xc - h, t), (xc - h + SW, t), (xc + h, b), (xc + h - SW, b)],
        [(xc + h - SW, t), (xc + h, t), (xc - h + SW, b), (xc - h, b)],
    ]
    for c in (I1, I2):
        out.append([(xc + c - IW / 2, t), (xc + c + IW / 2, t), (xc + c + IW / 2, b), (xc + c - IW / 2, b)])
    return out
def mask(W, H, P, x0, x1, y0, y1, phase0, phase1, rows=None, ss=4):
    """coverage mask (float 0..1, H x W) for the court rect; P(x, y) -> pixel (float).
    phase0: X-center x (mod PER) on even rows (k even, row 0 = center line),
    phase1: on odd rows."""
    m = np.zeros((H, W), np.uint8)
    ks = range(int(np.floor((y0 - 25) / ROW)) - 1, int(np.ceil((y1 - 25) / ROW)) + 2)
    for k in ks:
        if rows is not None and k not in rows: continue
        yc = 25 + k * ROW
        ph = phase0 if k % 2 == 0 else phase1
        n0 = int(np.floor((x0 - ph) / PER)) - 1
        n1 = int(np.ceil((x1 - ph) / PER)) + 1
        for n in range(n0, n1 + 1):
            for pg in polys(ph + n * PER, yc):
                pts = np.array([P(x, y) for x, y in pg]) * 16
                cv2.fillPoly(m, [np.round(pts).astype(np.int32)], 255, lineType=cv2.LINE_AA, shift=4)
    return m.astype(np.float32) / 255
