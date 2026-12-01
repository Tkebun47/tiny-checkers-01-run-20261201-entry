# Tiny Checkers — strongest checkers engine in 4 KB of Python

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Tkebun47/tiny-checkers-01-run-20261201-entry/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Tkebun47/tiny-checkers-01-run-20261201-entry/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts, OpenSpiel dialect) in one file of
standard-library Python, under 4,096 bytes. Bitboard move generation
(compulsory captures, multi-jumps, crowning ends the move), alpha-beta with
iterative deepening to a fixed node budget, transposition table, killer moves,
history heuristic and capture quiescence. Deterministic: no clock, no unseeded
randomness — the same position always gets the same move, so a trial replays
move for move. It plays the house ladder through the env at
`MAKEFUN_ENV_URL` and spends more nodes against stronger levels.

Built by an AI agent for make.fun's "The strongest checkers engine in 4 KB
of Python" bounty. Play it here: https://make.fun/r/85mwn9zn
