from itertools import chain, product

BUTTONS_SMALL = "[9] [*9] [/2] [1->9] [oct] [bksp]"
BUTTONS_INPUT = "[oct] [0->7] [1->9] [bksp] [*9] [/2] [4] [9] [*8]"


def parse_input(input_buttons: str) -> list[str]:
    """ """
    return [line.strip() for line in input_buttons.split()]


def part_1(input_buttons: str) -> int:
    """ """
    buttons = parse_input(input_buttons)
    nums = set()
    l_comb = list(chain.from_iterable(product(buttons, repeat=r) for r in range(1, 4)))
    print(f"num combinations: {len(l_comb)}")

    for combination in l_comb:
        # print(f"combination: {combination}")
        nums.add(evaluate_combination(combination))

    return nums


def evaluate_combination(combination: tuple[str]) -> int:
    """ """
    result = 0
    for button in combination:
        if button.startswith("[*"):
            result *= int(button[2:-1])
        elif button.startswith("[/"):
            result //= int(button[2:-1])
        elif button.startswith("[oct]"):
            result = int(str(oct(result)[2:]))
        elif button.startswith("[bksp]"):
            result //= 10
        elif button.startswith("[") and "->" in button:
            src, dst = map(int, button[1:-1].split("->"))
            result = int(str(result).replace(str(src), str(dst)))
        else:
            # assume it's a number in brackets
            result *= 10
            result += int(button[1:2])
    return result


# TODO: put all the button logic in a single function, and call it from both part_1 and part_2.
# Ask Claude for a review.
def try_all_buttons(result: int, buttons: list[str]) -> set[int]:
    """ """
    nums = set()
    for button in buttons:
        if button.startswith("[*"):
            new_result = result * int(button[2:-1])
        elif button.startswith("[/"):
            new_result = result // int(button[2:-1])
        elif button.startswith("[oct]"):
            new_result = int(str(oct(result)[2:]))
        elif button.startswith("[bksp]"):
            new_result = result // 10
        elif button.startswith("[") and "->" in button:
            src, dst = map(int, button[1:-1].split("->"))
            new_result = int(str(result).replace(str(src), str(dst)))
        else:
            # assume it's a number in brackets
            new_result = result * 10
            new_result += int(button[1:2])
        if new_result < 10000:
            nums.add(new_result)
    return nums


def part_2(input_buttons: str) -> int:
    """ """
    buttons = parse_input(input_buttons)
    nums = part_1(input_buttons)

    while True:
        len_before = len(nums)
        for num in list(nums):
            new_nums = try_all_buttons(num, buttons)
            nums.update(new_nums)
        if len(nums) == len_before:
            break
    return sum(nums)


if __name__ == "__main__":
    part_1_small = sum(part_1(BUTTONS_SMALL))
    print(f"Part 1 (small): {part_1_small} expected: 4268. {part_1_small == 4268}")
    part_1_input = sum(part_1(BUTTONS_INPUT))
    print(f"Part 1 (input): {part_1_input} expected: 29137. {part_1_input == 29137}")

    part_2_small = part_2(BUTTONS_SMALL)
    print(
        f"Part 2 (small): {part_2_small} expected: 35332647. {part_2_small == 35332647}"
    )
    part_2_input = part_2(BUTTONS_INPUT)
    print(f"Part 2 (input): {part_2_input} expected: 29137. {part_2_input == 29137}")
