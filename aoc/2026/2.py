SAMPLE_FILE = "sample.txt"
INPUT_FILE = "input.txt"

WAYPOINT_IDX = {"r": 6, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
WAYPOINT_CNT = len(WAYPOINT_IDX)


def get_distance(start, end):
    start_idx = WAYPOINT_IDX[start]
    end_idx = WAYPOINT_IDX[end]
    res = end_idx - start_idx
    if res <= 0:
        res += WAYPOINT_CNT
    return res


def get_total_distance(instruction, start='r'):
    total_distance = 0
    cur_waypoint = start
    for next_waypoint in instruction:
        total_distance += get_distance(cur_waypoint, next_waypoint)
        cur_waypoint = next_waypoint
    return total_distance


def read_input(file):
    with open(file, "r") as f:
        instruction = f.readline().strip()
        return instruction


def part_1(file):
    instruction = read_input(file)
    total_distance = get_total_distance(instruction)
    print(f"Part 1: {total_distance}")


def part_2(file):
    instruction = list(read_input(file))
    instruction.sort(reverse=True, key=lambda x: WAYPOINT_IDX[x])
    total_distance = get_total_distance(instruction)
    print(f"Part 2: {total_distance}")


if __name__ == "__main__":
    part_1(INPUT_FILE)
    part_2(INPUT_FILE)
