# bbgmhistoric

Real NBA jerseys and courts, season by season, for real-players leagues.

Load `team-info.json` in Global Settings > Real Data > Team Info:

https://raw.githubusercontent.com/achum5/bbgmhistoric/main/team-info.json

- `looks/<team>/jerseys/<season>-home.png`, `<season>-away.png`: 3D jersey skins
- `looks/<team>/courts/<season>.jpg`: whole floors
- `bugs/`: score bug fonts and pictures (today's team bugs and the national networks by era, under `national`)
- `looks/signs/<arena>.png`: an arena's name as its own signs have it (light, on nothing), linked by its `venue`'s `sign`
- `looks/boards/<arena>.bin`, `<arena>-light.png`: an arena's own 3D scoreboard, linked by its `venue`'s `board`
- `trophy` (first in team-info.json): the finals trophy at center court, written in as a picture
- `logos/ibb/<id>/<name>`: copies of the logos in `team-info.json` hosted on ImgBB (`https://i.ibb.co/<id>/<name>`). ImgBB often sends its CORS header twice, which browsers refuse, so the game's 3D pictures load these copies instead
- `allStar` (after `ball` in team-info.json): the All-Star game's look every season, `looks/allstar/jerseys/home.png` (the home side), `away.png` and `looks/allstar/courts/court.jpg` (the 2026 floor with its city, year and sponsor marks taken off)
- `balls/<season>-<maker>.png`: the printed side of the real game ball from that season on (`ball` in team-info.json), seen square on
- `shoes/<brand>/<name>.png`: real shoes from the side, linked by `shoes` in team-info.json: its `list` (every shoe, its brand, cut and colors), `players` (what each player wears, from which season, by srID), `deals` (whose shoes he wears, when which ones isn't known) and `common` (what everybody else wore, from which season, and how much of the league: a thousandth for a maker only its own players wear). Little-known brands' pictures are here but not listed. In a picture red is the shoe's own color, green the stripe's and blue the sole's, so one drawing does every colorway
- `gear/marks/<season>.png`: the league's and the gear maker's marks on headbands, wristbands, sleeves, tights and socks from that season on (`marks` in `gear`); `gear/marks/brands/<brand>.png`: one brand's mark, to pick for a player (`brands` in `gear`); `gear/draw/`: what draws them and the shoes
- `college` (last in team-info.json): the college level's 365 schools and their conferences, built from `college/` (see college/README.md), applied with Apply School Info in a league's League Settings

A season is the year it ends (1986 = 1985-86). See CREDITS.md for the sources.
