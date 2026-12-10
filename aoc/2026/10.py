from collections import deque
import heapq
import math

SAMPLE_FILE = "sample.txt"
INPUT_FILE = "input.txt"

DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def read_input(file):
    with open(file, "r") as f:
        grids = []
        current = []
        for line in f.readlines():
            stripped = line.strip()
            if stripped:
                current.append(stripped)
            elif current:
                grids.append(current)
                current = []
        if current:
            grids.append(current)
        return grids


def dist_to_shelter(grid):
    """Multi-source BFS from all shelters (`S`)."""
    q = deque()
    dist = {}
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch == "S":
                dist[(r, c)] = 0
                q.append((r, c))

    while q:
        r, c = q.popleft()
        for dr, dc in DIRS:
            nr, nc = r + dr, c + dc
            if (0 <= nr < len(grid) and 0 <= nc < len(grid[nr])
                    and grid[nr][nc] != "#" and (nr, nc) not in dist):
                dist[(nr, nc)] = dist[(r, c)] + 1
                q.append((nr, nc))
    return dist


def find_robots(grid):
    return tuple((r, c) for r, row in enumerate(grid)
                 for c, ch in enumerate(row) if ch == "@")


def step(grid, state, dr, dc):
    nxt = []
    for r, c in state:
        nr, nc = r + dr, c + dc
        if 0 <= nr < len(grid) and 0 <= nc < len(
                grid[nr]) and grid[nr][nc] != "#":
            nxt.append((nr, nc))
        else:
            nxt.append((r, c))
    return tuple(nxt)


def solve_region_indepdent(grid, dist):
    return sum(dist[p] for p in find_robots(grid))


def solve_region_broadcast(grid, dist):
    start = find_robots(grid)
    if not start:
        return 0

    h0 = max(dist[p] for p in start)
    heap = [(h0, h0, 0, start)]
    best_g = {start: 0}

    while heap:
        _, h, g, state = heapq.heappop(heap)
        if g > best_g[state]:
            continue
        if h == 0:
            return g

        ng = g + 1
        for dr, dc in DIRS:
            nxt = step(grid, state, dr, dc)
            if nxt not in best_g or ng < best_g[nxt]:
                best_g[nxt] = ng
                nh = max(dist[p] for p in nxt)
                heapq.heappush(heap, (ng + nh, nh, ng, nxt))
    return 0


def part_1(file):
    grids = read_input(file)
    ans = 1
    for grid in grids:
        dist = dist_to_shelter(grid)
        ans *= solve_region_indepdent(grid, dist)
    print(f"Part 1: {ans}")


def part_2(file):
    grids = read_input(file)
    ans = 1
    for grid in grids:
        dist = dist_to_shelter(grid)
        ans *= solve_region_broadcast(grid, dist)
    print(f"Part 2: {ans}")


if __name__ == "__main__":
    part_1(INPUT_FILE)
    part_2(INPUT_FILE)
