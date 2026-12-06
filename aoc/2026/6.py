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
    side_length = math.isqrt(len(graph))
    edge_distance = side_length - 1
    corners = [
        light_id for light_id, neighbors in graph.items()
        if len(neighbors) == 2
    ]

    origin_corner = corners[0]
    dist_from_origin = bfs_distances(graph, [origin_corner])
    adjacent_corner = next(corner for corner in corners[1:]
                           if dist_from_origin[corner] == edge_distance)
    dist_from_adjacent = bfs_distances(graph, [adjacent_corner])

    local_coords: dict[str, tuple[int, int]] = {}
    for light_id in (*anchors, target_id):
        row = (dist_from_origin[light_id] + dist_from_adjacent[light_id] -
               edge_distance) // 2
        col = (dist_from_origin[light_id] - dist_from_adjacent[light_id] +
               edge_distance) // 2
        local_coords[light_id] = (row, col)

    ref_anchor_id, (ref_target_x, ref_target_y) = next(iter(anchors.items()))
    ref_row, ref_col = local_coords[ref_anchor_id]

    for x_sign in (-1, 1):
        for y_sign in (-1, 1):
            for swap_axes in (False, True):
                oriented_ref_x, oriented_ref_y = _apply_orientation(
                    ref_row, ref_col, x_sign, y_sign, swap_axes)
                offset_x = ref_target_x - oriented_ref_x
                offset_y = ref_target_y - oriented_ref_y

                all_anchors_match = True
                for anchor_id, (expected_x, expected_y) in anchors.items():
                    anchor_row, anchor_col = local_coords[anchor_id]
                oriented_x, oriented_y = _apply_orientation(
                    anchor_row, anchor_col, x_sign, y_sign, swap_axes)
                if (oriented_x + offset_x, oriented_y + offset_y) != (
                        expected_x,
                        expected_y,
                ):
                    all_anchors_match = False
                    break

                if all_anchors_match:
                    target_row, target_col = local_coords[target_id]
                oriented_target_x, oriented_target_y = _apply_orientation(
                    target_row, target_col, x_sign, y_sign, swap_axes)
                return (oriented_target_x + offset_x,
                        oriented_target_y + offset_y)
    return [-1, -1]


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
