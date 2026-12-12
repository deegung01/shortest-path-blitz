# Shortest Path Blitz

`main.py` answers directed, non-negative shortest-path queries. It groups queries
by source and runs one early-terminating Dijkstra search per distinct source.

Run the bundled cases with:

```sh
python tests/run_local.py
```
