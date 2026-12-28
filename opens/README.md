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
- `straps.py`: every team's own `name` strap, its `cards` look (the story
  boards: injuries, streaks, standings, leaders) and matchup bar, after
  `locals.py`. Words a strap can use: `{lately}` (what its figures are of),
  `{figs}` or `{fig0}` `{of0}` ... `{fig3}` `{of3}`, `{more}`; a piece with
  `needs: "{more}"` is there only when that says something.
- `college_straps.py`: the same for the college networks, after `college.py` and
  `espn_college.py`.
- `four.py` (pictures: `four_art.py`): the titles of DAL, PHO, POR and UTA. The
  Lakers' broadcast has none in real life: it opens on the arena.
- To see them all at once: `tools/preview/sheets.py name|bar|card <width>
  [teams|national]` (under 500 wide: a phone's picture).
- `py tools/apply.py` puts each into the `leadIn` of its night in
  `../team-info.json`, of its team, or of its `../college/networks` file. Run
  again after any change; it leaves everything else alone.
- NBC, Big Ten Network and TNT college games: drawn, but a network needs its
  real score bug before the game can use it, and none has been seen yet.
- Keep everything that must be read inside the middle 4:3 (a phone's picture)
  and team names above the bottom eighth (the Skip button).
