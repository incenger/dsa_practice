from collections import deque

SAMPLE_FILE = "sample.txt"
INPUT_FILE = "input.txt"

DIRS = {"N": (-1, 0), "E": (0, 1), "S": (1, 0), "W": (0, -1)}
DELTA_TO_DIR = {delta: d for d, delta in DIRS.items()}
OPP = {"N": "S", "S": "N", "E": "W", "W": "E"}
PRINT_TIME = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

TILE_DIRS = {
    "|": "NS",
    "-": "EW",
    "F": "SE",
    "7": "SW",
    "L": "NE",
    "J": "NW",
}


def read_input(file):
    with open(file, "r") as f:
        board = [list(line.strip()) for line in f.readlines()]
        return board


def repair(board, single_loop=False):
    rows, cols = len(board), len(board[0])
    total_traces = sum(1 for r in range(rows) for c in range(cols)
                       if board[r][c] != "#")
    candidates = [[
        set(TILE_DIRS) if board[r][c] == "." else set() for c in range(cols)
    ] for r in range(rows)]
    queue = deque()

    # For Part 2: map each open chain endpoint to its opposite endpoint.
    end = {
        (r, c): (r, c)
        for r in range(rows)
        for c in range(cols) if board[r][c] != "#"
    }
    length = {pos: 1 for pos in end}
    merged_edges = set()

    def constrain(r, c, direction, connected):
        if board[r][c] != ".":
            return
        candidates[r][c] = {
            tile
            for tile in candidates[r][c]
            if (direction in TILE_DIRS[tile]) == connected
        }

    def try_deduce(r, c):
        if board[r][c] == "." and len(candidates[r][c]) == 1:
            board[r][c] = next(iter(candidates[r][c]))
            queue.append((r, c))

    def connect(u, v, allow_deduce=True):
        edge = (u, v) if u < v else (v, u)
        if edge in merged_edges:
            return
        merged_edges.add(edge)

        a, b = end[u], end[v]
        if a == v:  # Closing the final loop
            return
        new_len = length[a] + length[b]
        end[a] = b
        end[b] = a
        length[a] = length[b] = new_len

        # Block adjacent endpoints from closing a premature sub-loop.
        if 4 <= new_len < total_traces:
            delta = (b[0] - a[0], b[1] - a[1])
            if delta in DELTA_TO_DIR:
                d_ab = DELTA_TO_DIR[delta]
                constrain(a[0], a[1], d_ab, connected=False)
                constrain(b[0], b[1], OPP[d_ab], connected=False)
                if allow_deduce:
                    try_deduce(a[0], a[1])
                    try_deduce(b[0], b[1])

    # Pass 1: Filter each '.' cell using borders, obstructions, and known tiles.
    for r in range(rows):
        for c in range(cols):
            if single_loop and board[r][c] in TILE_DIRS:
                for d in TILE_DIRS[board[r][c]]:
                    dr, dc = DIRS[d]
                    connect((r, c), (r + dr, c + dc), allow_deduce=False)
            elif board[r][c] == ".":
                for d, (dr, dc) in DIRS.items():
                    nr, nc = r + dr, c + dc
                    if not (0 <= nr < rows
                            and 0 <= nc < cols) or board[nr][nc] == "#":
                        constrain(r, c, d, connected=False)
                    elif board[nr][nc] in TILE_DIRS:
                        constrain(r,
                                  c,
                                  d,
                                  connected=(OPP[d]
                                             in TILE_DIRS[board[nr][nc]]))

    # Pass 2: Seed the BFS with every '.' tile narrowed down to 1 candidate.
    for r in range(rows):
        for c in range(cols):
            try_deduce(r, c)

    # Pass 3: Multisource BFS propagating each newly deduced tile's 4 edges.
    while queue:
        r, c = queue.popleft()
        tile_dirs = TILE_DIRS[board[r][c]]
        for d, (dr, dc) in DIRS.items():
            nr, nc = r + dr, c + dc
            if not (0 <= nr < rows and 0 <= nc < cols) or board[nr][nc] == "#":
                continue
            connected = d in tile_dirs
            if board[nr][nc] == ".":
                constrain(nr, nc, OPP[d], connected=connected)
                try_deduce(nr, nc)
            if single_loop and connected:
                connect((r, c), (nr, nc))

    return board


def score(board):
    rows, cols = len(board), len(board[0])
    return sum(PRINT_TIME[board[r][c]] * (1 + r + 1000 * c)
               for r in range(rows) for c in range(cols)
               if board[r][c] in PRINT_TIME)


def part_1(file):
    board = repair(read_input(file), single_loop=False)
    print(f"Part 1: {score(board)}")


def part_2(file):
    board = repair(read_input(file), single_loop=True)
    print(f"Part 2: {score(board)}")


if __name__ == "__main__":
    part_1(INPUT_FILE)
    part_2(INPUT_FILE)
