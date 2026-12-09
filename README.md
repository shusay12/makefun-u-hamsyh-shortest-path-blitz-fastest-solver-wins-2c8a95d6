# Shortest Path Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/shusay12/makefun-u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/shusay12/makefun-u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Exact single-source shortest paths on large sparse directed graphs: Dijkstra
once per distinct query source, stopping as soon as that source's targets are
all settled, with answers cached by (source, target) for repeated queries.

## Run

```sh
python3 main.py
```

`main.py` (Python 3.13, stdlib only) reads the one case from
`/input/<id>.in` and writes its answers to `/output/<id>.out`. It never reads
standard input, never prints answers to standard output, makes no network
calls and shells out to nothing. Weights are exact integers (no floats), so
answers past 2^53 stay exact; `s == t` is 0; unreachable targets are -1.

Speed notes: one fast `bytes.split()` + `map(int, ...)` parse; parallel edges
collapsed to the lightest per (u, v); per-source distances kept in two
pre-allocated lists with a timestamp mark instead of a fresh O(N) list per
source; the heap search stops at the last target asked.
