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

    Finding step n with exact integer arithmetic:
        For p > L, let q = p - L >= 1. Step n writes positions [L_{n-1} + 1, L_n], 
        so p belongs to the unique integer n >= 1 satisfying:
            n(n - 1)/2 < q <= n(n + 1)/2.
        which is equivalent to:
            n(n - 1)/2 + 1 <= q <= n(n + 1)/2
        solve this:
            4n^2 - 4n + 1 <= 8q - 7 <= 4n^2 + 4n - 7
            (2n - 1)^2    <= 8q - 7 <  (2n + 1)^2   
        
        Taking r = isqrt(8q - 7) = floor(sqrt(8q - 7)) yields:
            2n - 1 <= r < 2n + 1    ==>  r in {2n - 1, 2n}
                                    ==>  r + 1 in {2n, 2n + 1}
                                    ==>  (r + 1) // 2 == n.

    Reverse-mapping p to its source position p':
        Step n copies [n, 2n - 1] in reverse into [L_{n-1} + 1, L_n].
        Let k = p - (L_{n-1} + 1) in [0, n - 1] be the 0-based offset of p in that
        block. Because the copy is reversed, p came from (2n - 1) - k.
        
        Substituting L_{n-1} + 1 = L_n - n + 1:
           p' = (2n - 1) - (p - (L_n - n + 1)) = L_n - p + n.
        Endpoints check: p = L_{n-1} + 1 -> p' = 2n - 1; p = L_n -> p' = n.

    Termination (strict decrease):
        Since p >= L_{n-1} + 1 and p' <= 2n - 1:
            p - p' >= (L_{n-1} - (2n - 1)) + 1 = L + (n - 2)(n - 3)/2 - 1.
        This is >= L - 1 >= 1 for all n >= 1 when L >= 2 (and >= 1 at n = 1 when L = 1), so p strictly decreases until p <= L.
    """

    seed_len = len(seed)
    while p > seed_len:
        q = p - seed_len
        n = (math.isqrt(8 * q - 7) + 1) // 2
        end_n = seed_len + n * (n + 1) // 2
        p = end_n - p + n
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
