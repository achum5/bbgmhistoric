# College School Info

Real names, colors, logos, 2026-27 conferences, arena seats and rivalries for the college level's 365 schools.

It is in the main Team Info file, as `college` (last), so one link loads the pro teams and the schools. Load it in Global Settings > Real Data > Team Info, then press Apply School Info in a league's League Settings:

https://raw.githubusercontent.com/achum5/bbgmhistoric/main/team-info.json

`school-info.json` here is the same part on its own.

- `schools.csv`: one row per school. `key` is the game's built-in school it replaces (never change it); the rest is what the game shows. Arena name, city and NCAA history are kept here for reference.
- `conferences.csv`, `rivalries.csv`: the same for conferences and rivalries (`when`: nov, dec or holiday for schools in different conferences).
- `logos/<school>.png` (and `logos/small/`), `conferences/<conf>.png`: replace any picture with your own under the same name.
- `arenas.csv`: a school's own 3D building. `building` is the game's building it plays in (whatever its seats); `files` yes = its branded copy, baked in its colors, in `arenas/bowl-school-<key>.bin` and `-light.webp`; `seat`, `seat_dark` (a building's second-color sections), `trim`, `bench` (its benches, where it has them; empty: the seats' color): the colors drawn on it. Schools not listed play in the game's grey copy their seats put them in.
- After editing a CSV, rebuild it (school-info.json and team-info.json's `college`): `python3 college/tools/build.py`. Logos missing from the repo are downloaded by the College logos workflow (pictures already here are never replaced).
