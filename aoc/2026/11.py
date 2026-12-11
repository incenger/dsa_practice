import re
import math

SAMPLE_FILE = "sample.txt"
INPUT_FILE = "input.txt"

NEG_INF = -math.inf
POS_INF = math.inf

LINE_RE = re.compile(r"^acc\s*=\s*(?:(acc)\s*\+\s*(-?\d+)|(-?\d+)\s*-\s*(acc))"
                     r"(?:\s+if\s+acc\s*([<>])\s*(-?\d+))?$")


def read_input(file):
    instructions = []
    with open(file, "r") as f:
        for lineno, raw_line in enumerate(f.readlines(), start=1):
            line = raw_line.strip()
            if not line:
                continue
            match = LINE_RE.match(line)
            if not match:
                raise ValueError(
                    f"Could not parse line {lineno}: {raw_line!r}")
            is_add = match.group(1) is not None
            op = "add" if is_add else "rsub"
            x = int(match.group(2) if is_add else match.group(3))
            cond_op = match.group(5)
            y = int(match.group(6)) if cond_op is not None else None
            instructions.append((op, x, cond_op, y))
    return instructions


def run_program(instructions, acc=2026):
    for op, x, cond_op, y in instructions:
        if cond_op == "<" and not (acc < y):
            continue
        if cond_op == ">" and not (acc > y):
            continue
        if op == "add":
            acc = acc + x
        else:
            acc = x - acc
    return acc


def _transform(lo, hi, op, x):
    if op == "add":
        return (
            NEG_INF if lo == NEG_INF else lo + x,
            POS_INF if hi == POS_INF else hi + x,
        )
    return (
        NEG_INF if hi == POS_INF else x - hi,
        POS_INF if lo == NEG_INF else x - lo,
    )


def count_location_ids(instructions, target: int = 2026):
    """Counts how many initial location ids reach each value as (lo, hi, count) intervals."""
    intervals = [(NEG_INF, POS_INF, 1)]

    for op, x, cond_op, y in instructions:
        pieces = []
        for lo, hi, cnt in intervals:
            if cond_op is None:
                pieces.append((*_transform(lo, hi, op, x), cnt))
            elif cond_op == "<":
                if lo < y:
                    pieces.append(
                        (*_transform(lo, min(hi, y - 1), op, x), cnt))
                if hi >= y:
                    pieces.append((max(lo, y), hi, cnt))
            else:  # cond_op == ">"
                if lo <= y:
                    pieces.append((lo, min(hi, y), cnt))
                if hi > y:
                    pieces.append(
                        (*_transform(max(lo, y + 1), hi, op, x), cnt))

        # Merge overlapping intervals by summing counts via a sweep line.
        events = {}
        cur = 0
        for lo, hi, cnt in pieces:
            if lo == NEG_INF:
                cur += cnt
            else:
                events[lo] = events.get(lo, 0) + cnt
            if hi != POS_INF:
                events[hi + 1] = events.get(hi + 1, 0) - cnt

        merged = []
        prev = NEG_INF
        for pos in sorted(events):
            delta = events[pos]
            if delta == 0:
                continue
            if cur > 0:
                merged.append((prev, pos - 1, cur))
            cur += delta
            prev = pos

        if cur > 0:
            merged.append((prev, POS_INF, cur))
        intervals = merged

    for lo, hi, cnt in intervals:
        if lo <= target <= hi:
            return cnt
    return 0


def part_1(file):
    instructions = read_input(file)
    ans = run_program(instructions, 2026)
    print(f"Part 1: {ans}")


def part_2(file):
    instructions = read_input(file)
    ans = count_location_ids(instructions, 2026)
    print(f"Part 2: {ans}")


if __name__ == "__main__":
    part_1(INPUT_FILE)
    part_2(INPUT_FILE)
