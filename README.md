# Tiny Checkers — 4 KB Bitboard Checkers Engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/reyzn02/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/reyzn02/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers (English draughts, OpenSpiel dialect) engine in a single
`main.py` of at most 4,096 bytes, standard library only, written for
make.fun's "The strongest checkers engine in 4 KB of Python" bounty.
It plays the house ladder through the env at `MAKEFUN_ENV_URL`
(`POST /game`, `POST /move`), up to 24 games a trial.

## Engine

- **Bitboard move generation** over the 32 dark squares, with
  compulsory captures, multi-jumps, and crowning that ends the move,
  exactly as the env's referee plays them (validated move-for-move
  against the env's `legal_moves` over full local trials).
- **Iterative-deepening PVS alpha-beta** to a fixed node budget per
  move (4,000 nodes with 20+ pieces, 6,000 with 12–19, 10,000 with
  fewer than 12; never a clock, so every trial replays byte for
  byte), with LMR, a transposition table shared across the whole
  trial, killer moves, history ordering, and capture quiescence
  (leaves are never positions with a capture to make). Root move
  choice breaks score ties by the previous iteration's ranking, so a
  deeper iteration that runs out of nodes can never flip the choice
  to a move the shallower search had already ranked below it.
- **Evaluation**: material (man 100, king 175) + piece-square terms
  (advancement, centre, back-rank) + a trade bonus that grows as
  pieces come off + tempo, with the 40-ply no-capture draw and the
  400-ply cap honoured inside the search.
- **Deterministic**: no wall clock, no unseeded randomness; a lone
  legal move is played at once without searching.

## Files

- `main.py` — the whole engine (≤ 4,096 bytes).
- `LICENSE` — MIT.
- `.makefun/owner.json` — wallet claim file.

## Local test evidence

- Move generation checked against the env's `legal_moves` at
  1,327 positions (0 mismatches) and at every served position of
  local practice trials (kit env server).
- Evaluation matches an independent reference implementation on
  200 random positions and 48 game positions (0 mismatches).
- Practice trial-0 (local, kit scorer, 24 games vs the house
  ladder): **Elo 1116, 3 wins, 14 draws, 7 losses** — drew the
  depth-8 and nodes-32k house levels, beat depth-6 twice. Total
  think 303.4 s of the 360 s trial clock; slowest single move
  1.87 s of the 10 s limit. `main.py` is 4,076 bytes.
- Practice trial-1 (local, kit scorer, 24 games vs the house
  ladder): **Elo 1186, 4 wins, 12 draws, 8 losses** — after the
  root tie-breaking fix (a deeper iteration that runs out of nodes
  can no longer flip the root move below the shallower search's
  ranking), up from 1116 in trial-0.
- Determinism: the same position returns the same move across
  fresh processes; `python3 -P -s main.py` runs clean against the
  kit env server.
