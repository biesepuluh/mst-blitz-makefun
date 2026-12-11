# Minimum Spanning Tree Blitz — fastest exact solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/biesepuluh/mst-blitz-makefun/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/biesepuluh/mst-blitz-makefun/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the make.fun bounty [Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).

`main.py` (Python 3.13, standard library only) reads the single graph in
`/input/<id>.in` and writes the exact minimum spanning tree total weight — or
`-1` when the graph is disconnected — to `/output/<id>.out`.

## Approach

- Parse the whole file as bytes and convert tokens with `map(int, data.split())`
  (C-speed tokenising and integer parsing, exact big integers for weights up
  to 2^62 − 1).
- Pack each non-loop edge into one integer `w << 32 | u << 16 | v` and drop it
  into one of 64 buckets keyed by the weight's top bits. Buckets are sorted
  lazily in order, so dense graphs stop after the lightest buckets instead of
  sorting every edge.
- Kruskal's algorithm over the bucketed order with an iterative union-find
  (path halving, union by size), stopping as soon as `n − 1` edges are taken.
  If the edges run out first, the graph is disconnected and the answer is `-1`.
- Shortcuts: `n == 1` answers `0`; `m < n − 1` answers `-1` without parsing
  the edge list.

Weights and the running total use Python's arbitrary-precision integers, so
answers beyond 2^63 are written in full.

## License

MIT — see `LICENSE`.
