# College TV networks

One file per network, `<slug>.json`: `network` (its name), `scoreBug` (as a
team looks file's), and as wanted `logo`, `logoDark`, `top` (gets the games
with a ranked school over the conference's own channel), `tourneys`
(`["national"]`, `["second"]`). Which conferences each carries, and its share
of their games, is in `../networks.csv` (`*` = every conference not listed).
`tools/build.py` puts the networks that have a file here into
`school-info.json` and `team-info.json`'s "college" as `networks`.

`mm-<slug>.json` are March Madness's: the national tournament only (no
row in `networks.csv`), 2025 on (`from`), one bar on all four networks with
only the network's mark changed (`tools/networks/marchmadness.py`). A
tournament game goes to one of them at random, the same one every time.

`leadIn` (how the network opens a game) comes from `../../opens/`: change it
there and run `opens/tools/apply.py`.
