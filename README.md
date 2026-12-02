[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/alvian166/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/alvian166/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers Engine

A checkers engine in 4 KB of Python for the make.fun bounty **"The
strongest checkers engine in 4 KB of Python"**
(tiny-checkers-01-run-20261201): 8x8 English draughts against a 12-level
house ladder, up to 24 games per trial.

## Engine

`main.py` (4,085 bytes) is the whole engine, standard library only,
deterministic: a fixed node budget per move, never a clock, so a live
trial and its replay agree move for move.

- Board as 32 dark squares, Zobrist keys with an incremental
  evaluation (man 100, king 300, advancement and centre piece-square
  terms), persistent transposition table.
- Negamax alpha-beta with principal-variation search, capture
  quiescence at the leaves, killer and history move ordering.
- Iterative deepening under a deterministic node budget that scales
  with the trial: 27,200 nodes a move early, tapering to 10,400 as
  the trial goes on, with an endgame boost when few pieces remain —
  and only a completed iteration ever replaces the best move (a
  budget-truncated iteration's comparisons are noise).
- Talks to the harness over HTTP (`/game`, `/move`, `/resign`) and
  plays the env's own legal moves at the root.

Local calibration on practice trial-0: **5W 16D 3L, ML Elo ≈ 1013,
272.7s of 360s think** — inside the clock with room to spare.

## License

MIT — see `LICENSE`.
