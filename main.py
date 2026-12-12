"""Shortest Path Blitz entry: grouped, early-stopping Dijkstra on CSR data."""

import heapq
import os


def main() -> None:
    input_dir = os.environ.get("INPUT_DIR", "/input")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")

    with os.scandir(input_dir) as entries:
        input_name = next(
            entry.name
            for entry in entries
            if entry.is_file() and entry.name.endswith(".in")
        )

    with open(os.path.join(input_dir, input_name), "rb") as source:
        tokens = iter(source.read().split())
        vertex_count = int(next(tokens))
        edge_count = int(next(tokens))
        query_count = int(next(tokens))

        # Count outgoing edges, then pack them into contiguous CSR ranges.
        offsets = [0] * (vertex_count + 2)
        origins = [0] * edge_count
        raw_heads = [0] * edge_count
        raw_weights = [0] * edge_count
        for edge in range(edge_count):
            origin = int(next(tokens))
            origins[edge] = origin
            raw_heads[edge] = int(next(tokens))
            raw_weights[edge] = int(next(tokens))
            offsets[origin + 1] += 1

        for vertex in range(vertex_count + 1):
            offsets[vertex + 1] += offsets[vertex]
        cursor = offsets[:-1].copy()
        heads = [0] * edge_count
        weights = [0] * edge_count
        for edge in range(edge_count):
            slot = cursor[origins[edge]]
            heads[slot] = raw_heads[edge]
            weights[slot] = raw_weights[edge]
            cursor[origins[edge]] = slot + 1
        del origins, raw_heads, raw_weights, cursor

        answers = [0] * query_count
        targets_by_source = {}
        answer_cache = {}
        for index in range(query_count):
            start = int(next(tokens))
            target = int(next(tokens))
            if start == target:
                answers[index] = 0
                answer_cache[(start, target)] = 0
                continue

            pair = (start, target)
            positions = answer_cache.get(pair)
            if positions is not None:
                positions.append(index)
                continue

            positions = [index]
            answer_cache[pair] = positions
            source_targets = targets_by_source.get(start)
            if source_targets is None:
                source_targets = {}
                targets_by_source[start] = source_targets
            source_targets[target] = positions

    heappop = heapq.heappop
    heappush = heapq.heappush
    for start, targets in targets_by_source.items():
        distances = {start: 0}
        heap = [(0, start)]
        while heap:
            distance, vertex = heappop(heap)
            if distance != distances[vertex]:
                continue

            positions = targets.pop(vertex, None)
            if positions is not None:
                answer_cache[(start, vertex)] = distance
                for index in positions:
                    answers[index] = distance
                if not targets:
                    break

            edge = offsets[vertex]
            edge_end = offsets[vertex + 1]
            while edge < edge_end:
                neighbor = heads[edge]
                candidate = distance + weights[edge]
                previous = distances.get(neighbor)
                if previous is None or candidate < previous:
                    distances[neighbor] = candidate
                    heappush(heap, (candidate, neighbor))
                edge += 1

        # Any target left after the heap is empty is unreachable. Keeping the
        # result in this cache coalesces repeated (source, target) queries.
        for target, positions in targets.items():
            answer_cache[(start, target)] = -1
            for index in positions:
                answers[index] = -1

    os.makedirs(output_dir, exist_ok=True)
    output_name = f"{input_name[:-3]}.out"
    with open(os.path.join(output_dir, output_name), "w", encoding="ascii", newline="\n") as output:
        output.write("\n".join(map(str, answers)))


if __name__ == "__main__":
    main()
