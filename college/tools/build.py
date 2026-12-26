import csv, json, os, re, unicodedata, sys
rows = list(csv.DictReader(open('college/schools.csv')))
confs = list(csv.DictReader(open('college/conferences.csv')))
rivs = list(csv.DictReader(open('college/rivalries.csv')))
BASE = 'https://raw.githubusercontent.com/achum5/bbgmhistoric/main/college/'
def slug(s):
    s=s.replace('\u2013','-').replace('\u2014','-')
    s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower().replace('&','')
    return re.sub(r'[^a-z0-9]+','-',s).strip('-')
# Tournament and event names (tourneys.json: the national and second
# tournaments, regions, rounds last first, the score bug strip's line and
# rounds, conference challenges; events.csv: the early-season events, most
# prestigious first, size 4 or 8 as the game plays them, when early / feast /
# xmas; conferences.csv tourney: each conference's tournament).
# Where they're played (sites.csv: the real buildings, by id - the game's
# GameSite: city, state, arena, seats, where, kind arena / dome / gym /
# ballroom; no arena where the event's building isn't known): an event's
# venue, a conference's tourney_site, the national tournament's sites by
# season and the showcases' (tourneys.json, ids).
# school: the school whose home it is (its key) - its own floor (courts/) is
# down there, unless the event or tournament has one of its own.
SITES = {}
HOME_FLOOR = {}
for v in csv.DictReader(open('college/sites.csv')):
    assert v['id'] not in SITES and v['kind'] in ('arena', 'dome', 'gym', 'ballroom'), v
    e = {'city': v['city'], 'state': v['state']}
    if v['arena']: e['arena'] = v['arena']
    e.update({'seats': int(v['seats']), 'latitude': float(v['latitude']), 'longitude': float(v['longitude']), 'kind': v['kind']})
    SITES[v['id']] = e
    if v.get('school'):
        assert v['school'] in {r['key'] for r in rows}, v
        HOME_FLOOR[v['id']] = BASE + 'courts/' + v['school'] + '.jpg'
def site_of(i):
    # an id, or {"id": ..., "court": "<file in courts/neutral/>"}: the real
    # floor there that season (+ "court2": the floor for its second game day,
    # when the floor changes between them - FIRST/SECOND ROUND)
    court = court2 = None
    if isinstance(i, dict):
        court = i.get('court'); court2 = i.get('court2'); i = i['id']
    assert i in SITES, i
    e = dict(SITES[i])
    if court:
        assert os.path.exists('college/courts/neutral/' + court), court
        e['court'] = {'floorImageURL': BASE + 'courts/neutral/' + court, 'floorLines': 'picture'}
        if court2:
            assert os.path.exists('college/courts/neutral/' + court2), court2
            e['court']['secondDayFloorImageURL'] = BASE + 'courts/neutral/' + court2
        # where the two teams' logos go on it (the real floor's, by each
        # bench): courts/neutral/<floor>.json {"teamSlots": [...]}
        side = 'college/courts/neutral/' + os.path.splitext(court)[0] + '.json'
        if os.path.exists(side):
            slots = json.load(open(side))['teamSlots']
            for t in slots:
                assert t['bench'] in ('left', 'right') and t['w'] > 0 and t['h'] > 0, t
            e['court']['teamSlots'] = slots
    elif i in HOME_FLOOR:
        e['court'] = {'floorImageURL': HOME_FLOOR[i], 'floorLines': 'picture'}
    return e
def png_size(f):
    with open(f, 'rb') as fh:
        head = fh.read(24)
    assert head[:8] == b'\x89PNG\r\n\x1a\n', f
    return int.from_bytes(head[16:20], 'big'), int.from_bytes(head[20:24], 'big')
names = json.load(open('college/tourneys.json'))
names['events'] = []
for v in csv.DictReader(open('college/events.csv')):
    assert v['size'] in ('4', '8') and v['when'] in ('early', 'feast', 'xmas'), v
    e = {'name': v['name'], 'size': int(v['size']), 'when': v['when']}
    if v.get('venue'): e['site'] = site_of({'id': v['venue'], 'court': v.get('court') or None})
    names['events'].append(e)
for season, ns in names.get('sites', {}).get('seasons', {}).items():
    for k, val in list(ns.items()):
        assert k in ('opening', 'first', 'regional', 'final', 'second'), (season, k)
        ns[k] = [site_of(i) for i in val] if isinstance(val, list) else site_of(val)
    assert len(ns.get('first', [0] * 8)) == 8 and len(ns.get('regional', [0] * 4)) == 4, season
# (The seasons not listed take theirs in turn from sites.pool: eight of
# "first" a season, four of "regional" - East, West, South, Midwest -, one of
# "finals".)
pool = names.get('sites', {}).get('pool', {})
for k, val in list(pool.items()):
    assert k in ('opening', 'first', 'regional', 'finals', 'second'), k
    pool[k] = [site_of(i) for i in val] if isinstance(val, list) else site_of(val)
assert len(pool.get('first', [])) % 8 == 0 and len(pool.get('regional', [])) % 4 == 0
for sc in names.get('showcases', []):
    if 'sites' in sc: sc['sites'] = [site_of(i) for i in sc['sites']]
assert len({e['name'] for e in names['events']}) == len(names['events'])
out = {'schools': {}, 'conferences': {}, 'rivalries': [], 'tourneyNames': names}
# A conference's tournament season by season (conf-tourneys.csv: its site
# that season and the real floor there, a file in courts/neutral/): a season
# with no floor of its own keeps the conference's last one at that site, and
# so does its tourney_site (the seasons not listed).
CT = {}
for r in csv.DictReader(open('college/conf-tourneys.csv')) if os.path.exists('college/conf-tourneys.csv') else []:
    assert int(r['season']) and r['site'] in SITES, r
    CT.setdefault(r['conf'], []).append(r)
for c in confs:
    e = {'name': c['name'], 'abbrev': c['abbrev'], 'imgURL': BASE + 'conferences/' + slug(c['abbrev']) + '.png'}
    if c['tier']: e['tier'] = int(c['tier'])
    if c.get('tourney'): e['tourney'] = c['tourney']
    floors = {}
    seasons = {}
    for r in sorted(CT.pop(c['key'], []), key=lambda r: int(r['season'])):
        court = r['court'] or floors.get(r['site'])
        if r['court']: floors[r['site']] = r['court']
        seasons[r['season']] = site_of({'id': r['site'], 'court': court} if court else r['site'])
    if seasons: e['tourneySites'] = seasons
    if c.get('tourney_site'):
        t = c['tourney_site']
        e['tourneySite'] = site_of({'id': t, 'court': floors[t]} if t in floors else t)
    out['conferences'][c['key']] = e
assert not CT, list(CT)
keys = {r['key'] for r in rows}
for ch in names['challenges']:
    assert all(k in out['conferences'] for k in ch['confs']), ch
# Showcases (tourneys.json): the same four schools every season, by key,
# two games on a neutral floor, "nov" (the second Tuesday) or "dec" (the
# last Saturday before Christmas).
for sc in names.get('showcases', []):
    assert len(sc['schools']) == 4 and all(k in keys for k in sc['schools']), sc
    assert sc['when'] in ('nov', 'dec'), sc
    for season, pairs in sc.get('seasons', {}).items():
        assert int(season) and all(len(p) == 2 and all(k in keys for k in p) for p in pairs), sc
for r in rows:
    f = slug(r['school'])
    out['schools'][r['key']] = {
        'region': r['school'], 'name': r['nickname'], 'abbrev': r['abbrev'],
        'colors': [r['color1'], r['color2'], r['color3']],
        'imgURL': BASE + 'logos/' + f + '.png', 'imgURLSmall': BASE + 'logos/small/' + f + '.png',
        'state': r['state'],
        'location': {'city': r['city'], 'latitude': float(r['latitude']), 'longitude': float(r['longitude'])},
        'stadiumCapacity': int(r['capacity']), 'conf': r['conf'],
    }
# Each school's home floor as broadcasts name it, and its town (a network's
# lead-in writes them, School.venue): its building's name in schools.csv
# without a "The" before it (unless all that's left is one plain word, or
# two), what follows " at " or ", Home of", "and" as "&"; the town where
# broadcasts put it, not the place the map does.
VENUE_CITY = {'OXF': 'Oxford', 'DAL': 'Dallas', 'LV': 'Las Vegas', 'GB': 'Green Bay'}
def venue_name(a):
    a = re.split(r' at |, Home of', a)[0]
    if a.startswith('The ') and a[4:] not in ('Coliseum', 'Field House', 'Pavilion', 'Arena'):
        a = a[4:]
    return a.replace(' and ', ' & ')
for r in rows:
    if r['arena']:
        out['schools'][r['key']]['venue'] = {'name': venue_name(r['arena']), 'city': VENUE_CITY.get(r['key'], r['city']), 'state': r['state']}
        # (signs/: its name as its own lit signs have it, light, on nothing.)
        if os.path.exists('college/signs/' + r['key'] + '.png'): out['schools'][r['key']]['venue']['sign'] = BASE + 'signs/' + r['key'] + '.png'
        # (-end: over its ends, where that says something else.)
        if os.path.exists('college/signs/' + r['key'] + '-end.png'): out['schools'][r['key']]['venue']['signEnd'] = BASE + 'signs/' + r['key'] + '-end.png'
# Each school's own building (the game's SchoolArena): one of the game's
# college buildings by key, and its branded copy's bake (arenas/), its seat
# colors (and its benches', where it has them).
for a in csv.DictReader(open('college/arenas.csv')):
    assert a['key'] in keys, a
    e = {'building': a['building']}
    if a['files'] == 'yes':
        e['bin'] = BASE + 'arenas/bowl-school-' + a['key'] + '.bin'
        e['light'] = BASE + 'arenas/bowl-school-' + a['key'] + '-light.webp'
    for k, col in (('seat', 'seat'), ('seatDark', 'seat_dark'), ('seatThird', 'seat_third'), ('bench', 'bench'), ('trim', 'trim'), ('band', 'band')):
        if a[col]: e[k] = a[col]
    # (paint: "material=#color ...", what else of the building is in its colors.)
    if a['paint']: e['paint'] = dict(p.split('=') for p in a['paint'].split())
    # (pads: the left basket's and the right one's, where not its first color.)
    if a['pads']: e['pads'] = a['pads'].split()
    out['schools'][a['key']]['arena'] = e
# Each school's real home floor (courts/<key>.jpg: the floor from above, on
# the game's wide floor frame, its own lines drawn in) and uniforms
# (jerseys/<key>-home|away.png), where courts.csv / jerseys.csv list them.
if os.path.exists('college/courts.csv'):
    for c in csv.DictReader(open('college/courts.csv')):
        assert c['key'] in keys, c
        assert os.path.exists('college/courts/' + c['key'] + '.jpg'), c
        out['schools'][c['key']]['court'] = {'floorImageURL': BASE + 'courts/' + c['key'] + '.jpg', 'floorLines': 'picture'}
        # Its conference's marks, painted in by the game (courts/conf-marks/
        # <key>.json: the floor picture comes without them): where each goes,
        # the mark as painted (a PNG at 40 px/ft, upright) while the school is
        # in that conference, and a new conference's logo's colors.
        # (The floor without them is <key>-clean.jpg; <key>.jpg keeps them
        # painted in, for leagues that took the file before.)
        cm = 'college/courts/conf-marks/' + c['key'] + '.json'
        if os.path.exists(cm):
            assert os.path.exists('college/courts/' + c['key'] + '-clean.jpg'), c
            out['schools'][c['key']]['court']['floorImageURL'] = BASE + 'courts/' + c['key'] + '-clean.jpg'
            slots = json.load(open(cm))['slots']
            for sl in slots:
                assert sl['conf'] in out['conferences'], (c['key'], sl)
                assert all(isinstance(sl[k], (int, float)) for k in ('x', 'y', 'w', 'h')), (c['key'], sl)
                for k in ('ink', 'light', 'ring', 'gap'):
                    if sl.get(k) is None: sl.pop(k, None)
                    else: assert re.fullmatch(r'#[0-9a-fA-F]{6}', sl[k]), (c['key'], k, sl[k])
                if sl.get('mark'):
                    f = 'college/courts/conf-marks/' + sl['mark']
                    w, h = png_size(f)
                    sl['markW'], sl['markH'] = round(w / 40, 3), round(h / 40, 3)
                    sl['mark'] = BASE + 'courts/conf-marks/' + sl['mark']
                    sl['logo'] = out['conferences'][sl['conf']]['imgURL']
                else:
                    sl.pop('mark', None)
            out['schools'][c['key']]['court']['confSlots'] = slots
if os.path.exists('college/jerseys.csv'):
    # key (or abbrev): the school; home/away: yes (jerseys/<key>-<side>.png)
    # or the picture's file name in jerseys/.
    for j in csv.DictReader(open('college/jerseys.csv')):
        k = j.get('key') or j.get('abbrev')
        assert k in keys, j
        skins = {}
        for side in ('home', 'away'):
            v = (j.get(side) or '').strip()
            if v:
                fn = v if v.endswith('.png') else k + '-' + side + '.png'
                assert os.path.exists('college/jerseys/' + fn), (k, fn)
                skins[side] = BASE + 'jerseys/' + fn
        if skins:
            out['schools'][k]['jerseySkins'] = skins
for v in rivs:
    assert v['a'] in keys and v['b'] in keys, v
    e = {'schools': [v['a'], v['b']]}
    if v['name']: e['name'] = v['name']
    if v['when']: e['when'] = v['when']
    if v['neutral'] == 'yes': e['neutral'] = True
    out['rivalries'].append(e)
# TV networks for college games: each one's bug from networks/<slug>.json,
# the conferences it carries (and its share of their games) from
# networks.csv ("*": every conference not listed).
import os
shares = list(csv.DictReader(open('college/networks.csv')))
nets = []
used = set()
for name in dict.fromkeys(r['network'] for r in shares):
    fn = 'college/networks/' + slug(name) + '.json'
    if not os.path.exists(fn):
        continue
    used.add(fn)
    n = json.load(open(fn))
    assert n['network'] == name, fn
    carried = {r['conf']: float(r['share']) for r in shares if r['network'] == name and r['conf'] != '*'}
    for c in carried:
        assert c in out['conferences'], c
    if carried: n['confs'] = carried
    other = [float(r['share']) for r in shares if r['network'] == name and r['conf'] == '*']
    if other:
        n['others'] = other[0]
        # (Not the conferences that have partners of their own listed: their
        # games stay on those, the ones built so far.)
        for c in dict.fromkeys(r['conf'] for r in shares if r['conf'] != '*'):
            n.setdefault('confs', {}).setdefault(c, 0)
    nets.append(n)
# And the ones only for the national tournaments (their files not named for
# a network in networks.csv: mm-cbs.json, March Madness's CBS, beside
# cbs.json, the season's).
for fn in sorted(os.listdir('college/networks')):
    if fn.endswith('.json') and 'college/networks/' + fn not in used:
        n = json.load(open('college/networks/' + fn))
        if n.get('tourneys'):
            nets.append(n)
if nets: out['networks'] = nets
# The real names and logos of the college pages, poll and national awards
# (brands.csv: the game's key, the name, a logo in brands/; the game's own
# name and no logo for what isn't listed).
brands = {}
for b in csv.DictReader(open('college/brands.csv')):
    e = {'name': b['name']} if b['name'] else {}
    if b['logo']:
        assert os.path.exists('college/brands/' + b['logo']), b
        e['imgURL'] = BASE + 'brands/' + b['logo']
    if e: brands[b['key']] = e
if brands: out['brands'] = brands
json.dump(out, open('college/school-info.json', 'w'), indent=1, ensure_ascii=False)
# The same, as "college" in team-info.json: one Team Info link for the pro
# teams and the schools (Global Settings > Team Info).
info = json.load(open('team-info.json'))
info.pop('college', None)
# The pro and college leagues' own logos (copies in leagues/), shown in place
# of the words on the game's Pro/College switch and on its history pages.
info['leagueLogos'] = {
    'pro': 'https://raw.githubusercontent.com/achum5/bbgmhistoric/main/leagues/nba.png',
    'college': 'https://raw.githubusercontent.com/achum5/bbgmhistoric/main/leagues/ncaa.png',
}
# And their names, in place of the word "League" in the game's menus, page
# titles and news.
info['leagueNames'] = {'pro': 'NBA', 'college': 'NCAA'}
info['college'] = out
with open('team-info.json', 'w') as fh:
    json.dump(info, fh, separators=(',', ':'), ensure_ascii=False)
# logo sources for the download job
src = [{'path': 'college/logos/' + slug(r['school']) + '.png', 'url': f"https://a.espncdn.com/i/teamlogos/ncaa/500/{r['espn_id']}.png"} for r in rows]
src += [{'path': 'college/conferences/' + slug(c['abbrev']) + '.png', 'url': 'https://en.wikipedia.org/w/index.php?title=Special:Redirect/file/' + c['logo_file'].replace(' ', '_') + '&width=500'} for c in confs]
json.dump(src, open('college/logo-sources.json', 'w'), indent=1)
print(len(out['schools']), len(out['conferences']), len(out['rivalries']), len(src))
