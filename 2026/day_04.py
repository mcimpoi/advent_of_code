def parse_input(input_fname: str) -> list[str]:
    """ """
    with open(input_fname, "r") as f:
        input_lines = f.readlines()

    return [line.strip() for line in input_lines]


def part_1(input_fname: str) -> int:
    """ """
    input_lines = parse_input(input_fname)
    res = 0
    for line in input_lines:
        res += num_instructions(line)
    return res


def num_instructions(line: str) -> int:
    # TODO: these two early checks are redundant - the second covers the first,
    # and starting the loop below at range(1, ...) would cover both.
    if len(set(line)) == 1:
        return 1
    if len(set([x for x in line if x != "?"])) == 1:
        return 1

    for candidate in range(2, len(line) + 1):
        # TODO: only `candidate` buckets are needed, not len(line).
        # TODO: speed (part 2 takes most of the ~15s): this fills every bucket before
        # checking any. Store the first non-? colour per slot (i % candidate) and
        # bail out on the first mismatch instead.
        buckets = [set() for _ in range(len(line))]
        for i, ch in enumerate(line):
            buckets[i % candidate].add(ch)
        ok = True
        for bucket in buckets:
            if len(bucket) > 2 or (len(bucket) == 2 and "?" not in bucket):
                ok = False
                break
        if ok:
            return candidate
    return len(line)


def part2(input_fname: str) -> int:
    """ """
    input_lines = parse_input(input_fname)
    # TODO: on the large input this gives 1902, not the expected 10000.
    # 1902 really is a valid period of the joined 20000-char string (and nothing
    # smaller is), so either 10000 is a placeholder (it's exactly 20000 / 2 -
    # try submitting 1902), or joining the lines isn't what part 2 asks for
    # (overlapping lines? different order? different question?).
    combined = "".join(input_lines)
    res = num_instructions(combined)
    return res


if __name__ == "__main__":
    res_p1_small = part_1("data/day_04_small.txt")
    print(f"Part 1 (small input): {res_p1_small} expected: 16. {res_p1_small == 16}")
    res_p1_large = part_1("data/day_04.txt")
    print(
        f"Part 1 (large input): {res_p1_large} expected: 8122. {res_p1_large == 8122}"
    )
    res_p2_small = part2("data/day_04_small2.txt")
    print(f"Part 2 (small input): {res_p2_small} expected: 16. {res_p2_small == 16}")
    res_p2_large = part2("data/day_04.txt")
    print(
        f"Part 2 (large input): {res_p2_large} expected: 10000. {res_p2_large == 10000}"
    )
