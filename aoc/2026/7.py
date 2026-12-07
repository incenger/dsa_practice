from functools import cache
from dataclasses import dataclass
import re

SAMPLE_FILE = "sample.txt"
INPUT_FILE = "input.txt"


@dataclass(frozen=True)
class At:
    name: str
    x: int
    y: int


@dataclass(frozen=True)
class Offset:
    name: str
    dx: int
    dy: int
    ref: str


@dataclass(frozen=True)
class Between:
    name: str
    a: str
    b: str


Rule = At | Offset | Between
Point = tuple[int, int]

_AT_RE = re.compile(r"([A-Z]+) is at ([+-]?\d+),([+-]?\d+)")
_OFFSET_RE = re.compile(r"([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)")
_BETWEEN_RE = re.compile(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)")


@cache
def read_input(file) -> list[Rule]:
    with open(file, "r") as f:
        rules: list[Rule] = []
        for raw_line in f.readlines():
            line = raw_line.strip()
            if not line:
                continue
            if m := _AT_RE.fullmatch(line):
                rules.append(At(m[1], int(m[2]), int(m[3])))
            elif m := _OFFSET_RE.fullmatch(line):
                rules.append(Offset(m[1], int(m[2]), int(m[3]), m[4]))
            elif m := _BETWEEN_RE.fullmatch(line):
                rules.append(Between(m[1], m[2], m[3]))
            else:
                raise ValueError(f"Unrecognized line: {line!r}")
        return rules


ORIGIN = "__origin__"


def find_locations(rules: list[Rule]) -> dict[str, tuple[int, int]]:
    # parent[u] = (p, dx, dy) means u = p + (dx, dy)
    parent: dict[str, tuple[str, int, int]] = {ORIGIN: (ORIGIN, 0, 0)}

    def find(u: str) -> tuple[str, int, int]:
        if u not in parent:
            parent[u] = (u, 0, 0)
            return parent[u]
        p, dx, dy = parent[u]
        if p == u:
            return (u, 0, 0)
        root, rdx, rdy = find(p)
        parent[u] = (root, dx + rdx, dy + rdy)
        return parent[u]

    def union(u: str, v: str, dx: int, dy: int) -> bool:
        """Record u = v + (dx, dy). Returns True if two groups merged."""
        ru, udx, udy = find(u)
        rv, vdx, vdy = find(v)
        if ru == rv:
            return False
        # Keep ORIGIN as the root whenever it participates
        if ru == ORIGIN:
            ru, rv = rv, ru
            udx, udy, vdx, vdy = vdx, vdy, udx, udy
            dx, dy = -dx, -dy
        parent[ru] = (rv, vdx + dx - udx, vdy + dy - udy)
        return True

    betweens: list[Between] = []
    for r in rules:
        match r:
            case At(name, x, y):
                union(name, ORIGIN, x, y)
            case Offset(name, dx, dy, ref):
                union(name, ref, dx, dy)
            case Between():
                betweens.append(r)

    changed = True
    while changed:
        changed = False
        by_ends: dict[tuple[str, str], tuple[str, int, int]] = {}
        by_mid_end: dict[tuple[str, str], tuple[str, int, int]] = {}

        for b in betweens:
            rm, mdx, mdy = find(b.name)
            ra, adx, ady = find(b.a)
            rb, bdx, bdy = find(b.b)

            # 1. Both endpoints in the same group
            if ra == rb:
                sx, sy = adx + bdx, ady + bdy
                if sx % 2 == 0 and sy % 2 == 0:
                    changed |= union(b.name, ra, sx // 2, sy // 2)
                continue

            # 2. Midpoint and one endpoint in the same group
            if rm == ra:
                changed |= union(b.b, rm, 2 * mdx - adx, 2 * mdy - ady)
                continue
            if rm == rb:
                changed |= union(b.a, rm, 2 * mdx - bdx, 2 * mdy - bdy)
                continue

            # 3. Same pair of endpoint groups -> link midpoints
            pair = (ra, rb) if ra < rb else (rb, ra)
            sx, sy = adx + bdx, ady + bdy
            if pair in by_ends:
                prev_m, psx, psy = by_ends[pair]
                if (sx - psx) % 2 == 0 and (sy - psy) % 2 == 0:
                    changed |= union(b.name, prev_m, (sx - psx) // 2,
                                     (sy - psy) // 2)
            else:
                by_ends[pair] = (b.name, sx, sy)

            # 4. Same (midpoint group, one endpoint group) -> link the other endpoints
            for r1, d1x, d1y, other in ((ra, adx, ady, b.b), (rb, bdx, bdy,
                                                              b.a)):
                key = (rm, r1)
                ox, oy = 2 * mdx - d1x, 2 * mdy - d1y
                if key in by_mid_end:
                    prev_o, pox, poy = by_mid_end[key]
                    changed |= union(other, prev_o, ox - pox, oy - poy)
                else:
                    by_mid_end[key] = (other, ox, oy)

    locations: dict[str, tuple[int, int]] = {}
    for name in list(parent):
        if name == ORIGIN:
            continue
        root, dx, dy = find(name)
        if root == ORIGIN:
            locations[name] = (dx, dy)
    return locations


def part_1(file):
    rules = read_input(file)
    location = find_locations(rules)
    print("Part 1: {},{}".format(*location["SHOVEL"]))


def part_2(file):
    rules = read_input(file)
    location = find_locations(rules)
    print("Part 1: {},{}".format(*location["X"]))


if __name__ == "__main__":
    part_1(INPUT_FILE)
    part_2(INPUT_FILE)
