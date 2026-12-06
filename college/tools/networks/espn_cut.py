from PIL import Image, ImageDraw
import io, base64
X0, Y0, W, H = 91, 49, 2304, 328
im = Image.open('plate_raw.png').convert('RGB').crop((X0, Y0, X0 + W, Y0 + H))
S = 4
m = Image.new('L', (W * S, H * S), 0)
d = ImageDraw.Draw(m)
def rr(x0, y0, x1, y1, tl=0, tr=0, br=0, bl=0):
    x0, y0, x1, y1 = [round((v) * S) for v in (x0 - X0, y0 - Y0, x1 - X0, y1 - Y0)]
    d.rectangle((x0, y0, x1, y1), fill=255)
    for r, cx, cy, sx, sy in ((tl, x0, y0, 1, 1), (tr, x1, y0, -1, 1), (br, x1, y1, -1, -1), (bl, x0, y1, 1, -1)):
        if r:
            r *= S
            box = (cx, cy, cx + sx * r, cy + sy * r)
            d.rectangle((min(box[0], box[2]), min(box[1], box[3]), max(box[0], box[2]), max(box[1], box[3])), fill=0)
            ex = (cx if sx > 0 else cx - 2 * r, cy if sy > 0 else cy - 2 * r)
            d.ellipse((ex[0], ex[1], ex[0] + 2 * r, ex[1] + 2 * r), fill=255)
rr(141.5, 49.5, 2342.5, 126, tr=9)            # strip
rr(91.5, 124.5, 2394.5, 376.6, tl=9, tr=34)   # bar, its white lip at the bottom
m = m.resize((W, H), Image.LANCZOS)
im.putalpha(m)
im.save('espn-plate.png')
buf = io.BytesIO(); im.save(buf, 'WEBP', quality=92, method=6)
open('espn-plate.webp', 'wb').write(buf.getvalue())
print(len(buf.getvalue()), len(base64.b64encode(buf.getvalue())))
