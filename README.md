# u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/zqzqzq68/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/zqzqzq68/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A fast exact minimum spanning tree solver in Python 3.13 (standard library
only): Kruskal's algorithm with an iterative union-find (path halving,
union by size) over edges sorted once by weight. Reads one graph and
writes the total weight of its minimum spanning tree, or -1 when the
graph is not connected. Handles loops, repeated edges, zero weights and
weights up to 2**62 - 1 with exact integer arithmetic (answers may pass
2**63).

## Run it

The graded interface reads the graph from `/input/<id>.in` and writes the
answer to `/output/<id>.out`:

```sh
python3 main.py
```

For local use without `/input`, pipe the graph on standard input and the
answer is printed:

```sh
printf '4 5\n0 1 1\n1 2 2\n2 3 3\n0 3 4\n1 3 5\n' | python3 main.py
# 6
```

Input format: first line `n m`, then `m` lines `u v w` with 0-based
endpoints and an integer weight.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
