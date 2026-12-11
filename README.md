# mst-blitz-fastest-solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/h05meigames/mst-blitz-fastest-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/h05meigames/mst-blitz-fastest-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A fast Minimum Spanning Tree solver in pure Python 3.13 stdlib — Kruskal's
algorithm with a C-speed edge sort and a path-halving, union-by-size
disjoint-set union. It reads one graph from stdin and prints the total MST
weight, or `-1` when the graph is disconnected. Written for the
[Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
bounty on [make.fun](https://make.fun/r/0ene8b3q).

## Usage

```sh
python3 main.py < graph.txt
```

Input format: first line `n m` (vertex count, edge count), then `m` lines
`u v w` (0-based endpoints, integer weight, may be negative). Output: a
single integer — the MST total weight, or `-1` if the graph is not
connected. A graph with at most one vertex prints `0`.

## How it works

- The whole stdin is read at once with `sys.stdin.buffer.read()` and parsed
  with a single `map(int, ...)` over the split tokens.
- Edge triples are rearranged into `(weight, u, v)` tuples with list
  slicing, then sorted once with the built-in Timsort — the sort key is the
  weight, so Kruskal's greedy order is exact and deterministic.
- Union-find uses path halving and union by size, with the hot loop kept
  tight (no function-call overhead per find).
- Early exits: `m < n - 1` can never connect `n` vertices, so it prints
  `-1` without sorting; self-loops and duplicate edges are handled
  naturally by the union-find (a self-loop always finds the same root).
- Negative weights, duplicate edges and equal weights are all supported;
  the total is an unbounded Python integer.
