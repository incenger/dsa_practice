from dataclasses import dataclass
import math

SAMPLE_FILE = "sample.txt"
INPUT_FILE = "input.txt"


@dataclass(frozen=True)
class PuzzleInput:
    seed: str
    password_start: int
    password_length: int


def read_input(file: str) -> PuzzleInput:
    with open(file, "r") as f:
        fields = {}
        for line in f.readlines():
            line = line.strip()
            key, value = line.split(":", maxsplit=1)
            fields[key.strip().lower()] = value.strip()
        return PuzzleInput(
            seed=fields["seed"],
            password_start=int(fields["password start"]),
            password_length=int(fields["password length"]),
        )


def char_at(seed: str, p: int) -> str:
    """Returns the 1-indexed character at position p without building the string.

    Let L = len(seed) and L_n be the string length after step n >= 1 (L_0 = L).
    Since step n appends n characters:
    L_n = L + 1 + 2 + ... + n = L + n(n + 1) / 2.

    So we can binary search to find which {n} does {p} falls into.
    Then the current {p} matches with n + L - p
    """
    seed_len = len(seed)
    while p > seed_len:
        lo, hi = 1, p - seed_len
        while lo < hi:
            mid = (lo + hi) // 2
            if seed_len + mid * (mid + 1) // 2 >= p:
                hi = mid
            else:
                lo = mid + 1
        n = lo
        block_end = seed_len + n * (n + 1) // 2
        p = n + (block_end - p)
    return seed[p - 1]


def part_1(file):
    puzzle = read_input(file)
    start = puzzle.password_start
    end = start + puzzle.password_length
    ans = "".join(char_at(puzzle.seed, p) for p in range(start, end))
    print(f"Part 1: {ans}")


def part_2(file):
    offset = 100000000000000
    puzzle = read_input(file)
    start = puzzle.password_start + offset
    end = start + puzzle.password_length
    ans = "".join(char_at(puzzle.seed, p) for p in range(start, end))
    print(f"Part 2: {ans}")


if __name__ == "__main__":
    part_1(INPUT_FILE)
    part_2(INPUT_FILE)
