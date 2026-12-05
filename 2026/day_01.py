from collections import Counter
from functools import reduce


def parse_input(input_fname: str) -> list[int]:
    """ """
    with open(input_fname, "r") as f:
        input_lines = f.readlines()

    return [int(line) for line in input_lines]


def part_1(input_fname: str) -> int:
    """ """
    container_ids = parse_input(input_fname)
    c = Counter(container_ids)
    top_three = c.most_common(3)
    print(f"Top three most common container IDs: {top_three}")
    return reduce(lambda x, y: x * y, [x for x, _ in top_three])


def part_2(input_fname: str) -> int:
    """ """
    container_ids = parse_input(input_fname)
    c = Counter(container_ids)
    bottom_three = c.most_common()[:-4:-1]
    return reduce(lambda x, y: x * y, [x for x, _ in bottom_three])


if __name__ == "__main__":
    res_p1_small = part_1("data/day_01_small.txt")
    print(
        f"Part 1 (small input): {res_p1_small} expected: 186276. {res_p1_small == 186276}"
    )
    res_p1_large = part_1("data/day_01.txt")
    print(
        f"Part 1 (large input): {res_p1_large} expected: 485695285. {res_p1_large == 485695285}"
    )

    res_p2_small = part_2("data/day_01_small.txt")
    print(
        f"Part 2 (small input): {res_p2_small} expected: 193050. {res_p2_small == 193050}"
    )
    res_p2_large = part_2("data/day_01.txt")
    print(
        f"Part 2 (large input): {res_p2_large} expected: 485695285. {res_p2_large == 485695285}"
    )
