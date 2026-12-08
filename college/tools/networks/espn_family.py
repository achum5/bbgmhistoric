# SEC Network's and ACC Network's college bugs and lead-in bars: ESPN's
# (espn.py, espn_leadin.py), each with its own mark - under the clock on
# the bug (Alex's Chicago State at Texas frames, refs/secn-bug-*.png in
# project files college/lead-in/espn-family/), in the middle of the
# matchup bar (his William & Mary at Ole Miss frame) - and SEC Network's
# strip: the building, then the town, no dash.
#   python3 espn.py [--inline] && python3 espn_family.py [--inline]
# (It reads the bug espn.py wrote: run it after, the same way.)
import copy, json, os, sys
import numpy as np
from PIL import Image
from espn_leadin import lead_in

HERE = os.path.dirname(os.path.abspath(__file__))
NETS = os.path.join(HERE, '..', '..', 'networks')
INLINE = '--inline' in sys.argv
ART = os.path.join(NETS, 'art')
BASE = 'https://raw.githubusercontent.com/achum5/bbgmhistoric/main/college/networks/art/'

def data(path, kind):
    import base64
    raw = open(os.path.join(HERE, path), 'rb').read()
    if INLINE:
        return f"data:{kind};base64," + base64.b64encode(raw).decode()
    os.makedirs(ART, exist_ok=True)
    name = os.path.basename(path)
    open(os.path.join(ART, name), 'wb').write(raw)
    return BASE + name

# ESPN's mark under the clock out of the bug's pictures (espn-base.webp,
# espn-glow.webp - its rows from 70): each row across it the line from
# what's either side of it, the dark band there being even across.
X0, X1, Y0, Y1 = 1028, 1272, 218, 302
def unmarked(src, dst, top):
    a = np.array(Image.open(os.path.join(HERE, src)).convert('RGBA')).astype(float)
    t = np.linspace(0, 1, X1 - X0 + 1)[None, :, None]
    rows = slice(Y0 - top, Y1 - top)
    left = a[rows, X0 - 4:X0 + 1].mean(axis=1, keepdims=True)
    right = a[rows, X1:X1 + 5].mean(axis=1, keepdims=True)
    a[rows, X0:X1 + 1] = left * (1 - t) + right * t
    Image.fromarray(a.round().astype(np.uint8)).save(os.path.join(HERE, dst), quality=92, method=6)
unmarked('espn-base.webp', 'espn-base-plain.webp', 0)
unmarked('espn-glow.webp', 'espn-glow-plain.webp', 70)

# Each network's logo, for the game's previews: its lead-in mark, cut to it.
def logo(src, dst):
    im = Image.open(os.path.join(HERE, src))
    im.crop(im.getchannel('A').getbbox()).save(os.path.join(HERE, dst), optimize=True)
logo('secn-li-mark.png', 'secn-logo.png')
logo('accn-li-mark.png', 'accn-logo.png')

espn = json.load(open(os.path.join(NETS, 'espn.json')))
for name, slug, short, box in (
    # SEC Network's mark measured off the frames; ACC Network's (no frame
    # yet) in the same place, as wide as its shape takes at that height.
    ("SEC Network", "sec-network", "secn", (1068, 213, 161, 73)),
    ("ACC Network", "acc-network", "accn", (1044, 222, 216, 56)),
):
    bug = copy.deepcopy(espn['scoreBug'])
    bug['image'] = data('espn-base-plain.webp', 'image/webp')
    for p in bug['pieces']:
        if p['show'] == 'image':
            p['image'] = data('espn-glow-plain.webp', 'image/webp')
    x, y, w, h = box
    at = next(i for i, p in enumerate(bug['pieces']) if p['show'] == 'image') + 1
    bug['pieces'].insert(at, {"show": "image", "x": x, "y": y, "w": w, "h": h,
                              "image": data(f'{short}-bug-mark.png', 'image/png'), "fit": "contain"})
    net = {
        "network": name,
        "logo": data(f'{short}-logo.png', 'image/png'),
        "scoreBug": bug,
        "leadIn": lead_in(data, f'{short}-li-mark.png', '{arena}| {city}, {state}', bug['teamColors']),
    }
    out = os.path.join(NETS, slug + '.json')
    json.dump(net, open(out, 'w'), separators=(',', ':'))
    print(out, os.path.getsize(out))
