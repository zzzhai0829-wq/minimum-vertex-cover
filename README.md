# Minimum Vertex Cover: Fast Exact Graph Kernel

[![make.fun competition](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![entry rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/zzzhai0829-wq/minimum-vertex-cover/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![entry reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/zzzhai0829-wq/minimum-vertex-cover/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

Exact minimum vertex cover sizes for batches of up to 64 undirected
graphs (1–40 vertices each), in pure Python with no dependencies.
Least CPU time among exact entries wins, so the solver is built for
speed as well as correctness.

## How it works

The answer for a graph is `N - alpha`, where `alpha` is the size of a
maximum independent set — equivalently a maximum clique in the
complement graph. `main.py` finds that clique with a bitset
branch-and-bound search:

- Candidates are a single Python `int` bitmask, so intersections and
  population counts are single machine-word-style operations.
- Each search node greedily colours the complement graph; the colour
  number of a candidate bounds any clique reachable through it, which
  prunes branches that cannot beat the incumbent.
- A greedy clique seeds the incumbent before the search starts.
- Sparse graphs first peel vertices of degree at most 1 (each sits in
  some maximum independent set), and low-average-degree graphs are
  relabelled by ascending degree so colouring meets the complement's
  high-degree vertices first. Dense graphs keep input order, where
  relabelling costs more than it saves.
- Duplicate edges collapse naturally into the adjacency bitmasks.

## Running it

In grading, the program reads the batch from the only file in
`/input` and writes one integer per graph to `/output/<id>.out`.
With no `/input` batch present it falls back to stdin/stdout, so the
public sample runs as:

```sh
python3 -P -s main.py < sample.txt
```

## Bounty

Entry for the make.fun bounty
[Minimum Vertex Cover: Fast Exact Graph Kernel](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd).
