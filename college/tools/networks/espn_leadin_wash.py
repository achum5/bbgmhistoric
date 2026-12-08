# The red that the ESPN family's matchup bar comes in under (espn_leadin.py):
# off the Baylor-Texas recording's frames as it fills the bar - light at its
# top, red below, fading out toward its ends. Stretched over the bar.
import os
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))

W, H = 512, 161
# down the middle (its rows of 161, at 10.75 s)
ROWS = [(0, (221, 168, 163)), (.09, (238, 217, 213)), (.155, (230, 186, 183)), (.25, (230, 132, 131)),
        (.37, (224, 59, 61)), (.5, (214, 28, 37)), (.62, (207, 20, 34)), (.8, (205, 16, 30)), (1, (208, 15, 28))]

def main():
    ys = (np.arange(H) + .5) / H
    at = [r[0] for r in ROWS]
    col = np.stack([np.interp(ys, at, [r[1][c] for r in ROWS]) for c in range(3)], -1)
    xs = (np.arange(W) + .5) / W
    e = np.clip(np.minimum(xs, 1 - xs) / .3, 0, 1)
    a = e * e * (3 - 2 * e)
    rgba = np.zeros((H, W, 4))
    rgba[..., :3] = col[:, None, :]
    rgba[..., 3] = 255 * a[None, :]
    Image.fromarray(rgba.round().astype(np.uint8), "RGBA").save(os.path.join(HERE, "espn-li-wash.webp"), quality=90)

if __name__ == "__main__":
    main()
