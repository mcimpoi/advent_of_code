from collections import Counter


def parse_input(input_fname: str) -> list[str]:
    """ """
    with open(input_fname, "r") as f:
        input_lines = f.readlines()

    return input_lines[0].strip()


def part_1(input_fname: str | None, program: str | None) -> int:
    """ """
    if input_fname is not None and program is None:
        program = parse_input(input_fname)

    crt_pos = 0
    offsets = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

    dist = 0

    for ch in program:
        if ch not in offsets:
            raise ValueError(f"Unexpected character: {ch}")
        crt_offset = crt_pos % 6
        if crt_offset < offsets[ch]:
            delta = offsets[ch] - crt_offset
            dist += delta

            crt_pos += delta
            # print(f"{offset_to_color[crt_pos % 6]=}, {crt_pos=}")
        elif crt_offset == offsets[ch]:
            crt_pos += 6
            dist += 6
        else:
            delta = 6 + offsets[ch] - crt_offset
            dist += delta
            crt_pos += delta
    return dist


def part_2(input_fname: str, program: str | None) -> int:
    """ """
    if input_fname is not None and program is None:
        program = parse_input(input_fname)
    c = Counter(program)
    new_program = (
        c["r"] * "r"
        + c["v"] * "v"
        + c["b"] * "b"
        + c["g"] * "g"
        + c["y"] * "y"
        + c["o"] * "o"
    )

    return part_1(None, new_program)


if __name__ == "__main__":
    for program, expected in (
        ("obbvb", 16),
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
    ):
        res_p1 = part_1(None, program)
        print(
            f"Part 1 (program: {program}): {res_p1} expected: {expected}. {res_p1 == expected}"
        )
    print(f"Part 1: {part_1('data/day_02.txt', None)}")

    for program, expected in (
        ("rybryb", 32),
        ("vrvbvg", 33),
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103),
    ):
        res_p2 = part_2(None, program)
        print(
            f"Part 2 (program: {program}): {res_p2} expected: {expected}. {res_p2 == expected}"
        )
    print(f"Part 2: {part_2('data/day_02.txt', None)}")
