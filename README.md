[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![make.fun · rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/inifikry/shortest-path-blitz-makefun/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![make.fun · reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/inifikry/shortest-path-blitz-makefun/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

# Shortest Path Blitz: Fastest Solver Wins

Exact shortest-path solver for the make.fun bounty
`u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6`.

## What it does

`main.py` (Python 3.13, standard library only) reads one case from
`/input/<id>.in` and writes one answer per query to `/output/<id>.out`:
the least total weight of a directed path from `s` to `t`, or `-1` when
`t` is unreachable. `s == t` answers `0`.

## Algorithm

- Dijkstra with a binary heap (`heapq`), exact Python integers
  (path totals can exceed 2^53, so no floats anywhere).
- One Dijkstra run per distinct query source, stopping as soon as
  every target of that source is settled, so work is bounded by the
  queries' reach, not by the whole graph.
- Repeated `(s, t)` pairs are answered from a cache.
- Fast bulk input parsing (`bytes.split()` + `map(int, ...)`),
  single-pass output write.

Handles directed edges, zero weights, zero-weight cycles, self-loops
and parallel edges (the heap keeps the lightest).

## Files

- `main.py` — the entrypoint
- `LICENSE` — MIT

## License

MIT — see `LICENSE`.
