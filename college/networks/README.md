# College TV networks

One file per network, `<slug>.json`: `network` (its name), `scoreBug` (as a
team looks file's), and as wanted `logo`, `logoDark`, `top` (gets the games
with a ranked school over the conference's own channel), `tourneys`
(`["national"]`, `["second"]`). Which conferences each carries, and its share
of their games, is in `../networks.csv` (`*` = every conference not listed).
`tools/build.py` puts the networks that have a file here into
`school-info.json` and `team-info.json`'s "college" as `networks`.
