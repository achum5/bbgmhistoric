# Puts the openings (../<id>.json, each made by its builder here) where the game
# reads them: into each broadcast's `leadIn` in team-info.json (a national
# night's, a team's own local one) and in college/networks/<slug>.json. Run
# again after any change to an opening, or after taking somebody else's
# team-info.json; then college/tools/build.py, which this does last.
#   py opens/tools/apply.py
import copy, json, os, subprocess, sys
from olib import BB, u

os.chdir(BB)
load = lambda f: json.load(open(f))
opens = lambda id: load(f"opens/{id}.json")


def given(at, id):
    """Its lead-in with this opening's parts for its own, the rest as it is."""
    at["leadIn"] = {**at.get("leadIn", {}), **opens(id)}


# ---- The nights the whole country sees
NIGHT = {("NBC", "Tue"): "nba-nbc-tue", ("NBC", "Sun"): "nba-nbc-sun", ("NBC", "openingNight"): "nba-nbc-opening", ("Peacock", "Mon"): "nba-peacock", ("Prime Video", "Thu"): "nba-prime",
         ("ESPN", "Wed"): "nba-espn", ("ESPN", "Fri"): "nba-espn", ("ESPN", "christmas"): "nba-christmas", ("ABC", "Sat"): "nba-abc"}
info = load("team-info.json")
now = [n for n in info["national"] if n.get("from") == 2026 and "to" not in n and not n.get("playoffs")]
left = dict(NIGHT)
for n in now:
    k = (n["network"], (n.get("nights") or [n.get("slate")])[0])
    given(n, left.pop(k))
assert not left, left


# The mark in the middle of ESPN's bar in the building: the night's own
# (NBA COURTSIDE where nothing else is said), and who presents it.
def bar(n, mark, by):
    n["leadIn"] = copy.deepcopy(n["leadIn"])
    ps = n["leadIn"]["matchup"]["pieces"]
    m = next(p for p in ps if p["show"] == "image" and p["w"] in (422, 420) and p["x"] in (748, 749))
    m.update(image=u(mark + ".webp"), x=749, w=420, **({"y": 80, "h": 113} if mark == "esn-bar-sat" else {"y": 95, "h": 86}), fit="contain")
    who = [p for p in ps if p["show"] == "text" and str(p.get("text", "")).startswith("PRESENTED BY")]
    if by:
        who[0]["text"] = f"PRESENTED BY {by}"
    elif who:
        ps[:] = [p for p in ps if p is not who[0] and not (p["show"] == "box" and p["y"] == who[0]["y"] and p["h"] == who[0]["h"])]


of = lambda net, k: next(n for n in now if n["network"] == net and (n.get("nights") or [n.get("slate")])[0] == k)
bar(of("ABC", "Sat"), "esn-bar-sat", "THE FARMER'S DOG")
bar(of("ESPN", "christmas"), "esn-bar-xmas", "STATE FARM")
# In the playoffs, and the Finals: the same bug, with no night's name on it.
info["national"] = [n for n in info["national"] if not (n.get("from") == 2026 and n.get("playoffs") and n["network"] in ("ESPN", "ABC"))]
for net, k, id in (("ESPN", "Wed", "nba-espn-playoffs"), ("ABC", "Sat", "nba-abc-playoffs")):
    n = copy.deepcopy(of(net, k))
    n.pop("nights")
    n["playoffs"] = True
    given(n, id)
    bar(n, "esn-bar-nba", None)
    info["national"].insert(info["national"].index(of(net, k)) + 1, n)

# ---- Each team's own
for f in sorted(os.listdir("opens")):
    if f.startswith("local-"):
        given(info[f[6:-5].upper()]["seasons"]["2026"]["scoreBug"], f[:-5])
json.dump(info, open("team-info.json", "w"), separators=(",", ":"), ensure_ascii=False)

# ---- College (the ones with a bug of their own there: the others' openings
# wait here for theirs)
for slug, id in {**{s: f"college-{s}" for s in ("espn", "sec-network", "acc-network", "fox", "cbs", "nbc", "big-ten-network", "tnt")}, **{f"mm-{s}": "college-march-madness" for s in ("cbs", "tbs", "tnt", "trutv")}}.items():
    f = f"college/networks/{slug}.json"
    if not os.path.exists(f):
        print("no network file yet:", slug)
        continue
    raw = open(f).read()
    n = json.loads(raw)
    given(n, id)
    json.dump(n, open(f, "w"), indent=1 if "\n" in raw.strip() else None, ensure_ascii=False, separators=None if "\n" in raw.strip() else (",", ":"))
subprocess.run([sys.executable, "college/tools/build.py"], check=True)
