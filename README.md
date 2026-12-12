# Shortest Path Blitz

[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/deegung01/shortest-path-blitz/rank.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/deegung01/shortest-path-blitz/reward.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Python 3.13 shortest-path solver for the make.fun blitz. It groups queries by
source, packs the directed graph as CSR arrays, and uses exact-integer Dijkstra
searches that stop as soon as every requested target is settled.

To run the public examples, set `KIT_EXAMPLES` to the kit examples directory
(containing `input/` and `reference/`), then run:

```sh
python tests/run_local.py
```
