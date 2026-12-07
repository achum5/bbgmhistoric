"""Builds college/high-schools.json: every US high school, for the college
level's recruits (the game picks each recruit's school from it).

Sources (public, US government): NCES Common Core of Data 2022 school
directory (public schools, through the Urban Institute's Education Data
API) and NCES Private School Universe Survey 2021-22. Plus, in
college/high-schools/: preps.csv (the national prep programs, some of them
basketball-only programs NCES doesn't list), mcdonalds.csv (McDonald's
All-Americans' high schools, from Wikipedia: how often a school turns out
top recruits) and d1-hometown-states.csv (where D1 players are from, ESPN
rosters 2022-23 to 2026-27; the game keeps its own copy of the shares).

  python3 college/tools/high_schools.py [cache dir]

Downloads into the cache dir (default /tmp/hs) only what isn't there yet.
"""
import csv, glob, io, json, os, re, sys, urllib.request, zipfile

CACHE = sys.argv[1] if len(sys.argv) > 1 else '/tmp/hs'
HERE = 'college/high-schools/'
os.makedirs(CACHE + '/ccd', exist_ok=True)
FIPS = [1, 2, 4, 5, 6, 8, 9, 10, 11, 12, 13, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 44, 45, 46, 47, 48, 49, 50, 51, 53, 54, 55, 56]


def get(url, path):
    if not os.path.exists(path):
        print('get', url)
        urllib.request.urlretrieve(url, path)
    return path


ccd = []
for f in FIPS:
    page, url = 1, f'https://educationdata.urban.org/api/v1/schools/ccd/directory/2022/?fips={f}'
    while url:
        d = json.load(open(get(url, f'{CACHE}/ccd/{f}-{page}.json')))
        ccd += d['results']
        url, page = d['next'], page + 1
pss_zip = get('https://nces.ed.gov/surveys/pss/zip/pss2122_pu_csv.zip', CACHE + '/pss.zip')
pss = list(csv.DictReader(io.TextIOWrapper(zipfile.ZipFile(pss_zip).open('pss2122_pu.csv'), encoding='latin-1')))

KEEP_UPPER = {'KIPP', 'IDEA', 'STEM', 'STEAM', 'JROTC', 'ROTC', 'IB', 'II', 'III', 'IV', 'VI', 'VII', 'VIII', 'IX', 'XI', 'XII', 'XXIII', 'JFK', 'MLK', 'LBJ', 'FDR', 'YMCA', 'NYC', 'USA', 'DC', 'AP', 'NSU', 'UCLA', 'LA', 'AZ', 'NJ', 'NY', 'KC', 'STL', 'ATL'}
SMALL = {'of', 'the', 'and', 'at', 'for', 'in', 'on', 'de', 'la', 'del', 'y'}
ABBR = {'ST': 'St.', 'MT': 'Mt.', 'FT': 'Ft.', 'JR': 'Jr.', 'SR': 'Sr.', 'DR': 'Dr.', 'HS': 'High School', 'H': 'H', 'SCH': 'School', 'ACAD': 'Academy', 'PREP': 'Prep', 'CHR': 'Christian', 'CTR': 'Center'}


def word(w, first):
    if w in KEEP_UPPER and not (w == 'LA' and not first):
        return w
    if w in ABBR:
        return ABBR[w]
    lo = w.lower()
    if lo in SMALL and not first:
        return lo
    if not re.search('[AEIOUY]', w) and len(w) <= 4 and w.isalpha():
        return w
    out = lo.capitalize()
    out = re.sub(r"^(Mc)([a-z])", lambda m: m[1] + m[2].upper(), out)
    out = re.sub(r"^(O')([a-z])", lambda m: m[1] + m[2].upper(), out)
    out = re.sub(r"([-/])([a-z])", lambda m: m[1] + m[2].upper(), out)
    return out


def title(s):
    s = re.sub(r'\bH S\b', 'HS', s.strip())
    ws = s.split()
    return ' '.join(word(w, i == 0) for i, w in enumerate(ws))


WORD_FIX = {'Dematha': 'DeMatha', 'Lasalle': 'LaSalle', 'Desoto': 'DeSoto', 'Dewitt': 'DeWitt', 'Deland': 'DeLand', 'Lavergne': 'LaVergne', 'Mcarthur': 'McArthur'}


def tidy(name):
    if name.isupper():
        name = title(name)
    m = re.match(r'^(.*) \((the|The|THE)\)$', name)
    if m:
        name = 'The ' + m[1]
    name = ' '.join(WORD_FIX.get(w, w) for w in name.split())
    name = re.sub(r'\s+', ' ', name).strip()
    name = re.sub(r'\b(HS|Hs|H\.S\.)$', 'High School', name)
    name = re.sub(r'\bHigh$', 'High School', name)
    name = re.sub(r'\bSr\.? High School$', 'Senior High School', name)
    return name


def town(s):
    return title(s) if s.isupper() else s.strip()


def share_9_12(lo, hi=12):
    lo = max(0, lo)
    return (hi - max(lo, 9) + 1) / (hi - lo + 1)


schools = {}  # (state, key) -> [name, town, boys]


def norm(name):
    n = name.lower().replace('&', 'and').replace('saint ', 'st ').replace('st. ', 'st ').replace('mount ', 'mt ').replace('mt. ', 'mt ')
    n = re.sub(r"[^a-z0-9 ]", ' ', n)
    drop = {'high', 'school', 'hs', 'senior', 'sr', 'the', 'of', 'jr', 'junior', 'and', 'secondary'}
    return ' '.join(w for w in n.split() if w not in drop)


def add(state, name, twn, boys):
    if boys < 5:
        return
    k = (state, norm(name), twn.lower())
    if k in schools:
        schools[k][2] = max(schools[k][2], boys)
    else:
        schools[k] = [name, twn, boys]


for r in ccd:
    lo = r['lowest_grade_offered']
    if (r['highest_grade_offered'] == 12 and r['school_type'] == 1 and r['school_status'] in (1, 3, 4, 5, 8)
            and r['virtual'] != 1 and lo is not None and lo <= 10 and (r['enrollment'] or 0) > 0):
        boys = r['enrollment'] * share_9_12(lo if lo >= 0 else 0) * 0.51
        add(r['state_location'], tidy(r['school_name']), town(r['city_location']), round(boys))
for r in pss:
    if r['HIGR2022'] != '17' or not r['MALES']:
        continue
    lo = max(0, int(r['LOGR2022']) - 5)
    boys = int(r['MALES']) * share_9_12(min(lo, 9))
    add(r['PSTABB'], tidy(r['PINST']), town(r['PCITY']), round(boys))

states = {}
for (st, _, _), row in schools.items():
    states.setdefault(st, []).append(row)
print('schools', len(schools), 'states', len(states))

# National preps: out of their state's list, into their own.
preps = list(csv.DictReader(open(HERE + 'preps.csv')))
prep_keys = {(p['state'], norm(p['name'])) for p in preps}
for st in states:
    states[st] = [r for r in states[st] if (st, norm(r[0])) not in prep_keys]

# How often a school turned out a McDonald's All-American (recent ones count
# more): its "power".
STATE_NAMES = {}
for st in states:
    pass
US = {'Alabama': 'AL', 'Alaska': 'AK', 'Arizona': 'AZ', 'Arkansas': 'AR', 'California': 'CA', 'Colorado': 'CO', 'Connecticut': 'CT', 'Delaware': 'DE', 'District of Columbia': 'DC', 'D.C.': 'DC', 'Florida': 'FL', 'Georgia': 'GA', 'Hawaii': 'HI', 'Idaho': 'ID', 'Illinois': 'IL', 'Indiana': 'IN', 'Iowa': 'IA', 'Kansas': 'KS', 'Kentucky': 'KY', 'Louisiana': 'LA', 'Maine': 'ME', 'Maryland': 'MD', 'Massachusetts': 'MA', 'Michigan': 'MI', 'Minnesota': 'MN', 'Mississippi': 'MS', 'Missouri': 'MO', 'Montana': 'MT', 'Nebraska': 'NE', 'Nevada': 'NV', 'New Hampshire': 'NH', 'New Jersey': 'NJ', 'New Mexico': 'NM', 'New York': 'NY', 'North Carolina': 'NC', 'N.C.': 'NC', 'North Dakota': 'ND', 'Ohio': 'OH', 'Oklahoma': 'OK', 'Oregon': 'OR', 'Pennsylvania': 'PA', 'Rhode Island': 'RI', 'South Carolina': 'SC', 'South Dakota': 'SD', 'Tennessee': 'TN', 'Texas': 'TX', 'Utah': 'UT', 'Vermont': 'VT', 'Virginia': 'VA', 'Washington': 'WA', 'West Virginia': 'WV', 'Wisconsin': 'WI', 'Wyoming': 'WY', 'Queens': 'NY', 'Brooklyn': 'NY', 'Bronx': 'NY'}


def home_state(h):
    parts = [p.strip() for p in h.replace(', U.S.', '').split(',')]
    for p in reversed(parts[1:]):
        if p in US.values():
            return p
        if p in US:
            return US[p]
    return None


def era_weight(y):
    return 1 if y >= 2015 else 0.6 if y >= 2005 else 0.3


prep_power = {norm(p['name']): 0 for p in preps}
power = {}
matched = unmatched = 0
for m in csv.DictReader(open(HERE + 'mcdonalds.csv')):
    w = era_weight(int(m['year']))
    n = norm(m['high_school'])
    hit = next((k for k in prep_power if n and (n == k or n.startswith(k) or k.startswith(n)) and len(n) >= 4), None)
    if n.startswith('monteverde'):
        hit = norm('Montverde Academy')
    if hit:
        prep_power[hit] += w
        matched += 1
        continue
    st = home_state(m['hometown'])
    if not st or st not in states:
        unmatched += 1
        continue
    rows = states[st]
    hometown = m['hometown'].split(',')[0].strip().lower()
    cands = [r for r in rows if norm(r[0]) == n] or [r for r in rows if n and norm(r[0]).startswith(n + ' ')]
    if len(cands) > 1:
        cands = [r for r in cands if r[1].lower() == hometown] or cands
    if len(cands) == 1 or (cands and len(n.split()) >= 2):
        r = max(cands, key=lambda r: r[2])
        power[id(r)] = power.get(id(r), 0) + w
        matched += 1
    else:
        unmatched += 1
print('mcdonalds matched', matched, 'unmatched', unmatched)

out_states = {}
for st in sorted(states):
    rows = sorted(states[st], key=lambda r: (-r[2], r[0]))
    out_states[st] = [[r[0], r[1], r[2]] + ([round(power[id(r)], 1)] if id(r) in power else []) for r in rows]
out = {
    'version': 1,
    'preps': [[p['name'], p['town'], p['state'], round(prep_power[norm(p['name'])] + 0.5, 1)] for p in preps],
    'states': out_states,
}
json.dump(out, open('college/high-schools.json', 'w'), separators=(',', ':'), ensure_ascii=False)
print('wrote', os.path.getsize('college/high-schools.json'), 'bytes,', sum(len(v) for v in out_states.values()), 'schools +', len(preps), 'preps')
