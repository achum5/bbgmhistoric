# py sheets.py name|bar|card [w] [teams...]: a sheet of every local's strap, bar or boards
import json, sys, os
BB = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + "/../../..")
info = json.load(open(BB + "/team-info.json"))
what, w, *ts = sys.argv[1:]; w = int(w); phone = w < 500
N = ["espn", "abc", "christmas", "prime", "nbc-tue", "peacock"]
A = [k for k in info if isinstance(info[k], dict) and os.path.exists(f"{BB}/opens/local-{k.lower()}.json")]
def team(k, wl, place):
    v = info[k]; s = dict(v)
    for y in sorted(v["seasons"], key=lambda y: int(y)):  # (each season's change stays till the next)
        if int(y) <= 2026: s |= {a: b for a, b in v["seasons"][y].items() if a in ("colors", "imgURL", "region", "name")}
    c = s.get("colors") or v.get("colors")
    return dict(abbrev=k, region=s.get("region"), name=s.get("name"), colors=c, imgURL=s.get("imgURL") or v.get("imgURL"), record=wl, place=place + " East", ord=place, group="East")
P = {"away": dict(name="Kentavious Caldwell-Pope", jerseyNumber="15", pos="SG", lately=dict(label="Last game vs MIL", figs=[dict(v="31", label="PTS"), dict(v="12", label="REB"), dict(v="9", label="AST"), dict(v="11/19", label="FG")], note="20+ points in 11 straight games")),
     "home": dict(name="Cade Cunningham", jerseyNumber="2", pos="PG", lately=dict(label="This season", figs=[dict(v="27.4", label="PTS"), dict(v="7.1", label="REB"), dict(v="9.2", label="AST")], note=None))}
P["home"]["lately"].pop("note")
SITE = lambda k: next((dict(arena=a.get("arena") or "", city=a.get("city") or "", state=a.get("state") or "") for a in [{**info[k], **info[k]["seasons"].get("2026", {})}]), {})
if what == "teams":  # for job.py
    json.dump({k: team(k, "12-4", "2nd") for k in A}, open("/tmp/o/teams.json", "w")); sys.exit()
cells, check = [], []
from itertools import count
for n, k in enumerate(N if ts == ["national"] else ts or sorted(A)):
    if k in N:
        nm = json.load(open(f"{BB}/opens/nba-{k}.json"))["name"]; a, b = team("LAL", "", ""), team("OKC", "", "")
        cells += [dict(bg="close0.jpg", title=k, bar=nm, of=dict(teams=[a, a], starters=[[P["away"]]] * 2)), dict(bg="close1.jpg", title=k, bar=nm, of=dict(teams=[b, b], starters=[[P["home"]]] * 2))]
        check.append([k, dict(name=nm)]); continue
    d = json.load(open(f"{BB}/opens/local-{k.lower()}.json")); check.append([k, {**info[k]["seasons"]["2026"]["scoreBug"].get("leadIn", {}), **d}]); lead = check[-1][1]
    foe = {"MIL": "LAL"}.get(k, "MIL" if n % 3 == 0 else "LAL" if n % 3 == 1 and k != "LAL" else "MIA" if k != "MIA" else "BOS")
    us, them = team(k, "12-4", "2nd"), team(foe, "9-8", "7th")
    if what == "name":
        cells += [dict(bg="close0.jpg", title=k, bar=lead["name"], of=dict(teams=[them, them], starters=[[P["away"]]] * 2, site=SITE(k))), dict(bg="close1.jpg", title=k, bar=lead["name"], of=dict(teams=[us, us], starters=[[P["home"]]] * 2, site=SITE(k)))]
    elif what == "bar" and "matchup" in lead:
        site = SITE(k); site = site if site["arena"] else dict(arena="Crypto.com Arena", city="Los Angeles", state="CA")
        cells.append(dict(bg="wide.jpg", title=k, bar=lead["matchup"], of=dict(teams=[them, us], site=site)))
    elif what == "card":
        inj = dict(id="injuries", shape="lists", title="Injury Report", lists=[[dict(main="Isaiah Stewart", sub="Sore Back · 4 games", value="Out")], [dict(main="Giannis Antetokounmpo", sub="Sprained Knee · 5 games", value="Out"), dict(main="Ryan Rollins", sub="Strained Calf · 3 games", value="Out")]], empty="No injuries")
        facts = dict(id="facts", shape="facts", title="Coming In", facts=[["Won 4 straight", "Last game: beat ATL 122-119"], ["Lost 5 straight", "Last game: lost to WAS 113-111"]])
        table = dict(id="standings", shape="table", title="Eastern Conference", places=[dict(rank=i + 1, name=x, wl=f"{14-i}-{3+i}", gb="-" if i == 0 else str(i), **({"side": 1} if i == 1 else {"side": 0} if i == 4 else {})) for i, x in enumerate(["Cavaliers", us["name"], "Celtics", "Knicks", them["name"], "Magic"])])
        cells += [dict(bg=b, title=k, card=dict(card=c, teams=[them, us], bars=lead)) for b, c in (("floor.jpg", inj), ("corner.jpg", facts), ("corner.jpg", table))]
cols = {"name": 4, "bar": 3, "card": 3}[what] if not phone else 4
if phone and what != "bar": pass
json.dump(dict(cols=cols, w=w, tall=int(w * (3 / 4 if phone else 9 / 16)), dpr=2 if phone else 1, cells=cells, check=check), open("/tmp/o/sheet.json", "w"))
