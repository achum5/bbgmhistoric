# The 2027 and 2028 NCAA tournament sites on the 2026 floor system (ncaa26.py):
# the announced cities and hosts, until the real floors are seen. A 2028 host
# is left off where it isn't confirmed.
#   python3 ncaa27.py [season-id ...] -> $OUT/ncaa-<season>-<id>.jpg, -2.jpg
import os, sys
from concurrent.futures import ProcessPoolExecutor
import ncaa26 as N
import floorkit as K
L = lambda n, **k: dict(file='logos/%s.png' % n, **k)
C = lambda n, **k: dict(file='conferences/%s.png' % n, **k)
B, G = N.bgr((18, 87, 181)), N.bgr((208, 208, 204))
FIRST = {2027: {
    'ppgpaints': dict(city='PITTSBURGH', accent='red', hosts=[L('duquesne', outline=True)]),
    'chihealth': dict(city='OMAHA', accent='green', hosts=[L('creighton', outline=True)]),
    'ariat': dict(city='FORT WORTH', accent='orange', hosts=[L('north-texas', outline=True)]),
    'numerica': dict(city='SPOKANE', accent='plum', hosts=[L('idaho')]),
    'spectrum': dict(city='CHARLOTTE', accent='green', logo_h=1.6, hosts=[L('charlotte', outline=True), C('acc', white=True)]),
    'targetcenter': dict(city='MINNEAPOLIS', accent='red', hosts=[L('minnesota', outline=True)]),
    'kfcyum': dict(city='LOUISVILLE', accent='orange', hosts=[L('louisville', outline=True)]),
    'golden1': dict(city='SACRAMENTO', accent='plum', hosts=[L('sacramento-state', outline=True)]),
}, 2028: {
    'bok': dict(city='TULSA', accent='orange', hosts=[]),
    'kia': dict(city='ORLANDO', accent='green', hosts=[]),
    'nationwide': dict(city='COLUMBUS', accent='red', hosts=[]),
    'delta': dict(city='SALT LAKE CITY', accent='plum', hosts=[]),
    'barclays': dict(city='BROOKLYN', accent='red', hosts=[]),
    'caseys': dict(city='DES MOINES', accent='orange', hosts=[]),
    'legacy': dict(city='BIRMINGHAM', accent='green', hosts=[]),
    'climatepledge': dict(city='SEATTLE', accent='plum', hosts=[]),
}}
REG = {2027: {
    'msg': dict(city='NEW YORK', block=B, text=N.WHITE, logo_h=1.6, hosts=[C('big-east', white=True), L('st-john-s', outline=True)]),
    'cryptocom': dict(city='LOS ANGELES', block=G, text=N.BLACK, hosts=[L('pepperdine', outline=True)]),
    'frostbank': dict(city='SAN ANTONIO', block=B, text=N.WHITE, hosts=[L('utsa', outline=True)]),
    'tmobilekc': dict(city='KANSAS CITY', block=G, text=N.BLACK, hosts=[C('big-12', white=True)]),
}, 2028: {
    'lenovo': dict(city='RALEIGH', block=B, text=N.WHITE, hosts=[L('nc-state')]),
    'chase': dict(city='SAN FRANCISCO', block=G, text=N.BLACK, hosts=[]),
    'aac': dict(city='DALLAS', block=B, text=N.WHITE, hosts=[]),
    'lca': dict(city='DETROIT', block=G, text=N.BLACK, hosts=[]),
}}
_hosted = N.hosted
N.hosted = lambda img, hosts, *a, **k: _hosted(img, hosts, *a, **k) if hosts else img
def one(a):
    season, i, k = a
    for day in (1, 2):
        s = '' if day == 1 else '-2'
        if k in FIRST[season]:
            img = N.first_round(FIRST[season][k], ('FIRST ROUND', 'SECOND ROUND')[day - 1], 70 + i)
        else:
            img = N.regional(REG[season][k], ('SWEET SIXTEEN', 'ELITE EIGHT')[day - 1], 90 + i)
        K.finish(img, os.path.join(N.OUT, 'ncaa-%d-%s%s.jpg' % (season, k, s)))
if __name__ == '__main__':
    os.makedirs(N.OUT, exist_ok=True)
    J = [(s, i, k) for s in FIRST for i, k in enumerate(list(FIRST[s]) + list(REG[s])) if not sys.argv[1:] or '%d-%s' % (s, k) in sys.argv[1:]]
    with ProcessPoolExecutor(4) as p: list(p.map(one, J))
