from collections import Counter

SAMPLE_FILE = "sample.txt"
INPUT_FILE = "input.txt"


def read_input(file):
    ids = []
    with open(file, "r") as f:
        for line in f.readlines():
            ids.append(int(line.strip()))
    return ids


def part_1(file):
    ids = read_input(file)
    id_counter = Counter(ids)
    ans = 1
    for id, _ in id_counter.most_common(3):
        ans *= id
    print(f"Part 1: {ans}")


def part_2(file):
    ids = read_input(file)
    id_counter = Counter(ids)
    ans = 1
    for id, _ in id_counter.most_common()[-3:]:
        ans *= id
    print(f"Part 2: {ans}")


if __name__ == "__main__":
    part_1(INPUT_FILE)
    part_2(INPUT_FILE)
