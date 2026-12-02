# Tiny Checkers — 4 KB Bitboard Engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/reyzn02/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/reyzn02/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine (OpenSpiel dialect) in one stdlib-only `main.py`
(≤ 4,096 bytes), for make.fun's "strongest checkers engine in 4 KB
of Python" bounty. Plays the house ladder via `MAKEFUN_ENV_URL`
(`POST /game`, `POST /move`), 24 games a trial.

## Engine

- **Bitboard move generation** over the 32 dark squares:
  compulsory captures, multi-jumps, crowning ends the move — as
  the env's referee plays them (validated move-for-move vs
  `legal_moves` over full local trials).
- **Iterative-deepening PVS alpha-beta** to a fixed node budget
  (4,000 nodes at 20+ pieces, 6,000 at 12–19, 10,000 below 12;
  no clock, so trials replay byte for byte), with LMR, a trial-wide
  transposition table, killer/history ordering, and capture
  quiescence (no leaf has a capture to make). Root ties break by the
  previous iteration's ranking; a deeper iteration out of nodes
  can never flip to a lower-ranked move.
- **Evaluation**: material (man 100, king 175) + piece-square terms
  (advancement, centre, back-rank) + a trade bonus growing as pieces
  come off + tempo; the 40-ply no-capture draw and 400-ply cap are
  honoured in search.
- **Deterministic**: no wall clock, no unseeded randomness; a lone
  legal move is played at once.

## Files

`main.py` — the whole engine. `LICENSE` — MIT. `.makefun/owner.json` — claim file.

## Local evidence

- Move generation vs the env's `legal_moves` at 1,327 positions:
  0 mismatches.
- Evaluation matches an independent reference: 200 random + 48
  game positions, 0 mismatches.
- Trial-0 (local kit scorer, 24 games vs house ladder):
  **Elo 1116, 3 wins, 14 draws, 7 losses** — drew depth-8 and
  nodes-32k levels, beat depth-6 twice. Think 303.4 s / 360 s;
  slowest move 1.87 s / 10 s. `main.py` is 4,076 bytes.
- Trial-1 (local kit scorer, 24 games vs house ladder):
  **Elo 1186, 4 wins, 12 draws, 8 losses** — after the root
  tie-breaking fix (see Engine), up from 1116 in trial-0.
- Determinism: same position, same move across fresh processes;
  `python3 -P -s main.py` runs clean.
