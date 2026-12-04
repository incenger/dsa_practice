SAMPLE_FILE = "sample.txt"
INPUT_FILE = "input.txt"


def read_input(file):
    barcodes = []
    with open(file, "r") as f:
        for line in f.readlines():
            barcodes.append(line.strip())
    return barcodes


def can_print(barcode, k):
    buckets = [None] * k
    for idx, ch in enumerate(barcode):
        if ch == "?":
            continue
        bucket_idx = idx % k
        if buckets[bucket_idx] is None:
            buckets[bucket_idx] = ch
        elif ch != buckets[bucket_idx]:
            return False
    return True


def find_shortest_inst(barcode):
    for i in range(1, len(barcode) + 1):
        if can_print(barcode, i):
            return i
    return -1


def part_1(file):
    barcodes = read_input(file)
    total_length = sum(find_shortest_inst(barcode) for barcode in barcodes)
    print(f"Part 1: {total_length}")


def part_2(file):
    barcodes = read_input(file)
    barcode = "".join(barcodes)
    print(f"Part 1: {find_shortest_inst(barcode)}")


if __name__ == "__main__":
    part_1(INPUT_FILE)
    part_2(INPUT_FILE)
