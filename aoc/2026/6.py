from collections import defaultdict
from collections import deque
import math

SAMPLE_FILE = "sample.txt"
INPUT_FILE = "input.txt"


def read_input(file):
    graph = defaultdict(list)
    with open(file, encoding='utf-8') as f:
        for line in f.readlines():
            line = line.strip()
            source, destinations = line.split("-")
            for destination in destinations.split(","):
                destination = destination.strip()
                graph[source].append(destination)
                graph[destination].append(source)
    return graph


def bfs_distances(graph, sources):
    dist = {src: 0 for src in sources}
    queue = deque(dist)
    while queue:
        u = queue.popleft()
        next_dist = dist[u] + 1
        for v in graph[u]:
            if v not in dist:
                dist[v] = next_dist
                queue.append(v)
    return dist


def part_1(file):
    # BFS from 4 corners
    # Find corners
    graph = read_input(file)
    corners = [
        node for node, neighbors in graph.items() if len(neighbors) == 2
    ]
    distances = bfs_distances(graph, corners)
    max_dist = max(distances.values())
    centers = [
        node for node, distance in distances.items() if distance == max_dist
    ]
    print(f"Part 1: {centers[0]}")


def try_trilaterate(graph, anchors, target_id):
    # End up with 13 candidates on the input
    distances = bfs_distances(graph, [target_id])
    (a0, (x0, y0)), *rest = anchors.items()
    d0 = distances[a0]
    # |x - x0| + |y - y0| = d0
    candidates = {(x0 + dx, y0 + sy * (d0 - abs(dx)))
                  for dx in range(-d0, d0 + 1)
                  for sy in (-1, 1)}
    return [(x, y) for x, y in candidates if all(
        abs(x - ax) + abs(y - ay) == distances[a] for a, (ax, ay) in rest)]


def _apply_orientation(row, col, x_sign, y_sign, swap_axes):
    if swap_axes:
        return (x_sign * col, y_sign * row)
    return (x_sign * row, y_sign * col)


def find_coordinates(graph, anchors, target_id):
    """
    Because every light (x, y) lies inside the grid's bounding box [x_min, x_max] × [y_min, y_max], 
    distances from the corners have no absolute-value sign flips:

    - Bottom-left (x_min, y_min): dist = (x - x_min) + (y - y_min), so (x + y) - dist equals the exact same constant x_min + y_min for all 3 anchors.
    - Top-left (x_min, y_max): dist = (x - x_min) + (y_max - y), so (x - y) - dist equals the exact same constant x_min - y_max for all 3 anchors.

    Since the 3 anchors are non-collinear (IMPORTANT), once we find those two corners, we recover x + y and x - y for the target id directly:

    """
    corners = [
        light_id for light_id, neighbors in graph.items() if len(neighbors) == 2
    ]
    bottom_left_dists = None
    top_left_dists = None
    min_x_plus_y = 0
    min_x_minus_y = 0

    for corner in corners:
        distances = bfs_distances(graph, [corner])
        sum_estimates = {
            (x + y) - distances[anchor_id]
            for anchor_id, (x, y) in anchors.items()
        }
        if len(sum_estimates) == 1:
            bottom_left_dists = distances
            min_x_plus_y = next(iter(sum_estimates))

        diff_estimates = {
            (x - y) - distances[anchor_id]
            for anchor_id, (x, y) in anchors.items()
        }
        if len(diff_estimates) == 1:
            top_left_dists = distances
            min_x_minus_y = next(iter(diff_estimates))

    target_x_plus_y = min_x_plus_y + bottom_left_dists[target_id]
    target_x_minus_y = min_x_minus_y + top_left_dists[target_id]
    target_x = (target_x_plus_y + target_x_minus_y) // 2
    target_y = (target_x_plus_y - target_x_minus_y) // 2
    return (target_x, target_y)

def part_2(file):
    graph = read_input(file)
    if file == SAMPLE_FILE:
        anchors = {'1': (11, 20), '2': (10, 22), '3': (12, 20)}
        target_id = '7'
    else:
        anchors = {'1': (47, 30), '2': (29, 59), '3': (56, 35)}
        target_id = '2026'
    coordinates = find_coordinates(graph, anchors, target_id)
    print(f"Part 2: {coordinates[0]},{coordinates[1]}")


if __name__ == "__main__":
    part_1(INPUT_FILE)
    part_2(INPUT_FILE)
