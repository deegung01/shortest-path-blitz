# Shortest Path Blitz — exact single-source shortest paths, fast

[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/deegung01/shortest-path-blitz/rank.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/deegung01/shortest-path-blitz/reward.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Python 3.13 entry for the make.fun bounty "Shortest Path Blitz". Reads one case
from `/input/<id>.in` (N M Q, then M edges u v w, then Q queries s t), writes
exact shortest-path answers (Python integers, no floats) to `/output/<id>.out`,
one line per query, `-1` when unreachable. Groups queries per source, runs one
heap-based Dijkstra per distinct source with early stop when all its targets are
settled, and caches repeated (s,t) pairs.

Local check: `python tests/run_local.py` (uses the kit's public examples).

License: MIT (see LICENSE).
