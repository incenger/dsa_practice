from collections import defaultdict
from collections import Counter

SAMPLE_FILE = "sample.txt"
INPUT_FILE = "input.txt"


def read_input(file):
    trees = []
    with open(file, "r") as f:
        for row_idx, row in enumerate(f.readlines()):
            row = row.strip()
            for col_idx, ch in enumerate(row):
                if ch == '#':
                    trees.append((row_idx, col_idx))
    return trees


def part_1(file):
    trees = read_input(file)
    trees = set(trees)
    square = 0
    for r1, c1 in trees:
        for r2, c2 in trees:
            if r1 < r2 and c1 < c2 and r2 - r1 == c2 - c1 and (
                    r1, c2) in trees and (r2, c1) in trees:
                square += 1
    print(f"Part 1: {square}")


def part_2(file):
    trees = read_input(file)
    mid_counter = defaultdict(Counter)
    for idx, (r1, c1) in enumerate(trees):
        for r2, c2 in trees[idx + 1:]:
            mid = (r1 + r2, c1 + c2)
            dr = r2 - r1
            dc = c2 - c1
            if dr < 0 or (dr == 0 and dc < 0):
                dr, dc = -dr, -dc
            mid_counter[mid][dr, dc] += 1
    square = 0
    for vec_count in mid_counter.values():
        for (dr, dc), count in vec_count.items():
            if dc > 0:
                perp_vec = (dc, -dr)
                square += count * vec_count[perp_vec]
    print(f"Part 2: {square}")


if __name__ == "__main__":
    part_1(INPUT_FILE)
    part_2(INPUT_FILE)
