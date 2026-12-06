import numpy as np
from PIL import Image
src = np.asarray(Image.open('/mnt/project-files/college/score-bugs/refs/espn-bug-commentators.jpg').convert('RGB')).astype(float)
img = src.copy()
def H(x0, y0, x1, y1):
    # each row: straight blend from just left of the box to just right
    L = img[y0:y1, x0-4:x0-1].mean(axis=1)
    Rr = img[y0:y1, x1+1:x1+4].mean(axis=1)
    t = np.linspace(0, 1, x1 - x0)[None, :, None]
    img[y0:y1, x0:x1] = L[:, None] * (1 - t) + Rr[:, None] * t
def V(x0, y0, x1, y1):
    T = img[y0-4:y0-1, x0:x1].mean(axis=0)
    B = img[y1+1:y1+4, x0:x1].mean(axis=0)
    t = np.linspace(0, 1, y1 - y0)[:, None, None]
    img[y0:y1, x0:x1] = T[None] * (1 - t) + B[None] * t
H(420, 58, 2075, 116)      # strip text
H(126, 144, 362, 204)      # 13 DUKE
H(2046, 144, 2362, 204)    # 3 FLORIDA
H(138, 214, 316, 358)      # D logo
H(2146, 220, 2366, 356)    # gator
H(722, 150, 885, 312)      # away score
H(1600, 150, 1765, 312)    # home score
H(660, 300, 948, 358)      # away dashes
H(1538, 300, 1828, 358)    # home dashes
H(952, 290, 1036, 350)     # P box
def W(x0, y0, x1, y1, sx=1004):
    img[y0:y1, x0:x1] = img[y0:y1, sx:sx+6].mean(axis=1)[:, None]
W(1016, 170, 1112, 250)    # 1st
W(1124, 170, 1362, 250)    # clock
W(1372, 170, 1482, 250)    # shot clock
Image.fromarray(img.clip(0,255).astype(np.uint8)).save('plate_raw.png')
