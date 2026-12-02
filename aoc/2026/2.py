from collections import Counter

SAMPLE_FILE = "sample.txt"
INPUT_FILE = "input.txt"

WAYPOINT_IDX = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
WAYPOINT_CNT = len(WAYPOINT_IDX)


def get_distance(start, end):
    start_idx = WAYPOINT_IDX[start]
    end_idx = WAYPOINT_IDX[end]
    res = end_idx - start_idx
    if res <= 0:
        res += WAYPOINT_CNT
    return res


def read_input(file):
    with open(file, "r") as f:
        instruction = f.readline().strip()
        return instruction


def part_1(file):
    instruction = read_input(file)
    total_distance = 0
    cur_waypoint = 'r'
    for next_waypoint in instruction:
        total_distance += get_distance(cur_waypoint, next_waypoint)
        cur_waypoint = next_waypoint
    print(f"Part 1: {total_distance}")


def part_2(file):
    instruction = read_input(file)
    waypoint_counter = Counter(instruction)
    total_distance = 0
    cur_waypoint = 'r'

    while waypoint_counter:
        next_waypoint = None
        max_next_dist = 0
        for waypoint in waypoint_counter:
            dist = get_distance(cur_waypoint, waypoint)
            if dist > max_next_dist:
                max_next_dist = dist
                next_waypoint = waypoint

        total_distance += get_distance(cur_waypoint, next_waypoint) + (
            waypoint_counter[next_waypoint] - 1) * WAYPOINT_CNT
        cur_waypoint = next_waypoint
        waypoint_counter.pop(cur_waypoint)

    print(f"Part 2: {total_distance}")


if __name__ == "__main__":
    part_1(INPUT_FILE)
    part_2(INPUT_FILE)
