# The colors ESPN shows each school in (its bug's glow, espn_glow.py): ESPN's
# own, from its team list - Wake Forest and Purdue gold, Duke 00539b. Where
# ESPN has a school in black or a gray too dark to glow (33 of them, mostly a
# blank in ESPN's list - Bellarmine, Tarleton), the first of ESPN's second
# color and the school's own (schools.csv) that shows: Army gold, Cincinnati
# red; a color before a gray. Writes networks/espn-colors.csv (key, abbrev, espn, espn_alt, bug).
# Run from the repo's root: python3 college/tools/networks/espn_colors.py
import csv, json, urllib.request
URL = 'https://site.api.espn.com/apis/site/v2/sports/basketball/mens-college-basketball/teams?limit=1000'
teams = {t['team']['id']: t['team'] for t in json.load(urllib.request.urlopen(URL))['sports'][0]['leagues'][0]['teams']}
def rgb(h):
    h = (h or '').lstrip('#').lower()
    return [int(h[i:i + 2], 16) for i in (0, 2, 4)] if len(h) == 6 else None
# As the bug lights it (espn.py's GLOW, in CSS): c / max(c), less for a gray.
def lit(c):
    M, m = max(c), min(c)
    return [v * 255 / max(M, 255 - (M - m) * 6, 1) for v in c]
def shows(h, colorful):
    c = rgb(h)
    return (c is not None and max(lit(c)) >= 90 and min(c) < 230
            and (not colorful or max(c) - min(c) >= 0.3 * max(c)))
# As ESPN's own channels show them where that's not its list's color: Ole
# Miss red on SEC Network, not ESPN's navy; Chicago State's own green, not
# ESPN's 006700 (Alex's frames, 12-08).
SEEN = {'MISS': 'cf142b', 'CHST': '006a4e'}
rows = []
for s in csv.DictReader(open('college/schools.csv')):
    t = teams.get(s['espn_id'], {})
    espn, alt = (t.get('color') or '').lower(), (t.get('alternateColor') or '').lower()
    # (a color before a gray: Eastern Illinois blue, not ESPN's gray)
    pick = espn if shows(espn, False) else next(
        (h for colorful in (True, False) for h in (alt, s['color1'], s['color2'], s['color3']) if shows(h, colorful)), 'a3a19e')
    pick = SEEN.get(s['abbrev'], pick)
    rows.append({'key': s['key'], 'abbrev': s['abbrev'], 'espn': espn, 'espn_alt': alt, 'bug': '#' + pick.lstrip('#').lower()})
with open('college/networks/espn-colors.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
changed = [r for r in rows if r['bug'].lstrip('#') != r['espn']]
print(len(rows), 'schools;', len(changed), 'not in ESPN\'s first color:')
for r in changed:
    print(' ', r['abbrev'], r['espn'] or '-', '->', r['bug'])
