# College School Info

Real names, colors, logos, 2026-27 conferences, arena seats and rivalries for the college level's 365 schools.

It is in the main Team Info file, as `college` (last), so one link loads the pro teams and the schools. Load it in Global Settings > Real Data > Team Info, then press Apply School Info in a league's League Settings:

https://raw.githubusercontent.com/achum5/bbgmhistoric/main/team-info.json

`school-info.json` here is the same part on its own.

- `schools.csv`: one row per school. `key` is the game's built-in school it replaces (never change it); the rest is what the game shows. Arena name, city and NCAA history are kept here for reference.
- `conferences.csv`, `rivalries.csv`: the same for conferences and rivalries (`when`: nov, dec or holiday for schools in different conferences).
- `logos/<school>.png` (and `logos/small/`), `conferences/<conf>.png`: replace any picture with your own under the same name.
- Tournament and event names: `conferences.csv` `tourney` (each conference's tournament), `events.csv` (the early-season events, most prestigious first: the best schools go to the first; `size` 4 or 8 as the game plays them, `when` early / feast / xmas; dates, site and real field size are notes), `tourneys.json` (the NCAA Tournament and NIT names, the regions, each tournament's rounds listed from the title game back, the score bug strip's line and round names, conference challenges by their two conference keys, showcases: the same four schools by key every season, two games on a neutral floor, `when` nov (the second Tuesday) or dec (the last Saturday before Christmas), the pairings in turn). A league picks up new event names from its next season's schedule; Apply School Info renames the current season's.
- Real names and logos of the college pages, poll and national awards: `brands.csv` (`key` the game's: efficiencyRatings, bracketology, top25, classRankings, hallOfFame, poy, dpoy, foy, smoy, mip, aa, def, af; `name`; `logo` a picture in `brands/`, blank for none). What isn't listed keeps the game's own name. Award names show on every season, old ones too.
- `arenas.csv`: a school's own 3D building. `building` is the game's building it plays in (whatever its seats); `files` yes = its branded copy, baked in its colors, in `arenas/bowl-school-<key>.bin` and `-light.webp`; `seat`, `seat_dark` (a building's second-color sections), `trim`, `bench` (its benches, where it has them; empty: the seats' color): the colors drawn on it. Schools not listed play in the game's grey copy their seats put them in.
- `jerseys.csv`: a school's real uniforms, painted from photos of this season's games: `home` / `away` yes = `jerseys/<key>-home.png` / `-away.png` (or a file name in `jerseys/`). Alternates seen this season are kept beside them as `jerseys/<key>-alt-<name>.png` (put one in `home` or `away` to wear it).
- After editing a CSV, rebuild it (school-info.json and team-info.json's `college`): `python3 college/tools/build.py`. Logos missing from the repo are downloaded by the College logos workflow (pictures already here are never replaced).
- High schools: `high-schools.json` is every US high school (25,435 from the NCES public and private school lists, by state, with each school's boys in grades 9-12) and the national prep programs (`high-schools/preps.csv`). The game picks each recruit's high school from it: home states go by where D1 players are from (`high-schools/d1-hometown-states.csv`, ESPN rosters), the best recruits go to the preps and the schools that turn out McDonald's All-Americans (`high-schools/mcdonalds.csv`) far more often. School Info links it as `highSchools`. Rebuild it with `python3 college/tools/high_schools.py` (downloads the NCES lists), then `build.py`.
