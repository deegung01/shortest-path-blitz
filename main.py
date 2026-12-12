"""Shortest Path Blitz entry: grouped, early-terminating Dijkstra searches."""

import heapq
import os


def main() -> None:
    input_dir = os.environ.get("INPUT_DIR", "/input")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")

    with os.scandir(input_dir) as entries:
        input_name = next(entry.name for entry in entries if entry.is_file() and entry.name.endswith(".in"))
    input_path = os.path.join(input_dir, input_name)
    output_path = os.path.join(output_dir, f"{input_name[:-3]}.out")

    with open(input_path, "rb") as source:
        tokens = iter(source.read().split())
        vertex_count = int(next(tokens))
        edge_count = int(next(tokens))
        query_count = int(next(tokens))

        graph = [[] for _ in range(vertex_count + 1)]
        for _ in range(edge_count):
            origin = int(next(tokens))
            destination = int(next(tokens))
            weight = int(next(tokens))
            graph[origin].append((destination, weight))

        answers = [None] * query_count
        pending = {}
        cached = {}
        for index in range(query_count):
            start = int(next(tokens))
            target = int(next(tokens))
            if start == target:
                answers[index] = 0
                cached[(start, target)] = 0
                continue
            targets = pending.get(start)
            if targets is None:
                targets = {}
                pending[start] = targets
            positions = targets.get(target)
            if positions is None:
                targets[target] = [index]
            else:
                positions.append(index)

    heappop = heapq.heappop
    heappush = heapq.heappush
    for start, target_positions in pending.items():
        distances = {start: 0}
        heap = [(0, start)]
        remaining = len(target_positions)
        while heap:
            distance, node = heappop(heap)
            if distance != distances[node]:
                continue

            positions = target_positions.get(node)
            if positions is not None:
                cached[(start, node)] = distance
                for index in positions:
                    answers[index] = distance
                remaining -= 1
                if remaining == 0:
                    break

            for neighbor, weight in graph[node]:
                candidate = distance + weight
                previous = distances.get(neighbor)
                if previous is None or candidate < previous:
                    distances[neighbor] = candidate
                    heappush(heap, (candidate, neighbor))

        if remaining:
            for target, positions in target_positions.items():
                if (start, target) not in cached:
                    cached[(start, target)] = -1
                    for index in positions:
                        answers[index] = -1

    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="ascii", newline="\n") as output:
        output.write("\n".join(map(str, answers)))


if __name__ == "__main__":
    main()
