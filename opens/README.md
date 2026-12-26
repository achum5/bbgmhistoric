# Broadcasts' openings

How each broadcast opens a game, one file each: `open` (its `title`, its
`matchup` screen, `over: "city"` where it goes over a shot of the city or the
building, as local ones do), `wipe` (between shots), `star` (a player's card),
`name` (the strap under a player), and for some `matchup` (the bar over the
wide shot). A scene is `width` x `height` with `pieces`: pictures, text, logos,
boxes, each with how it comes in, moves and goes. `art/` holds their pictures
and lettering.

- `nba-*.json`: the national nights. `local-*.json`: a team's own broadcast.
  `college-*.json`: a college network's.
- Drawn by `tools/` (`espn_nba.py`, `nbc.py`, `locals.py`, ...; the pictures by
  the `*_art.py` beside them). Change them there, not in the JSON.
- `py tools/apply.py` puts each into the `leadIn` of its night in
  `../team-info.json`, of its team, or of its `../college/networks` file. Run
  again after any change; it leaves everything else alone.
- NBC, Big Ten Network and TNT college games: drawn, but a network needs its
  real score bug before the game can use it, and none has been seen yet.
- Keep everything that must be read inside the middle 4:3 (a phone's picture)
  and team names above the bottom eighth (the Skip button).
