# Shortest Path Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/iskananik92-hub/shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/iskananik92-hub/shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

The fastest exact single-source shortest path solver for large sparse
directed graphs, in Python 3.13 with the standard library only.

## How it works

`main.py` reads one case from `/input/<id>.in` and writes the answers to
`/output/<id>.out` (standard input is closed, standard output is not read).

- **Dijkstra once per distinct query source** (binary heap via `heapq`),
  stopping the moment every target asked from that source is settled —
  never one search per query, never past the last target.
- **Exact integers throughout**: path totals can reach ~10^16, past 2^53,
  so no floats are used anywhere.
- **No per-source O(N) reset**: distance arrays are allocated once and
  reused across sources with timestamp ("seen") arrays.
- **Zero-weight edges, cycles, parallel edges (lightest wins naturally),
  self-loops, directed-only edges, unreachable targets (`-1`), and
  `s == t` (answer `0` without a search)** are all handled.

## Run

```sh
python3.13 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

## License

MIT — see [LICENSE](LICENSE).
