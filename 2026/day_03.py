def read_grid(input_fname: str) -> list[list[str]]:
    """ """
    with open(input_fname, "r") as f:
        input_lines = f.readlines()
    return [list(line.strip()) for line in input_lines]


def part_1(input_fname: str) -> int:
    """ """
    grid = read_grid(input_fname)
    print(f"grid size: {len(grid)}x{len(grid[0])}")
    grid_sz = len(grid[0])
    res = 0
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == "#":
                for k in range(1, grid_sz):
                    if r + k >= len(grid) or c + k >= len(grid[0]):
                        break
                    if (
                        grid[r][c + k] == "#"
                        and grid[r + k][c] == "#"
                        and grid[r + k][c + k] == "#"
                    ):
                        res += 1
    return res


def part_2(input_fname: str) -> int:
    """now "rotated" squares count as well
    e.g. (0, 1), (1, 4), (3, 0), (4, 3) is a valid square.
    also (0, 2), (2, 0), (2, 4), (4, 2) is a valid square.
    """
    grid = read_grid(input_fname)
    print(f"grid size: {len(grid)}x{len(grid[0])}")
    grid_sz = len(grid[0])
    res = 0
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == "#":
                for dx in range(1, grid_sz):
                    for dy in range(0, grid_sz):
                        if (
                            r + dx + dy < len(grid)
                            and c - dx >= 0
                            and c + dy < len(grid[0])
                            and grid[r + dx][c + dy] == "#"
                            and grid[r + dy][c - dx] == "#"
                            and grid[r + dx + dy][c + dy - dx] == "#"
                        ):
                            res += 1

    return res


if __name__ == "__main__":
    print(part_1("data/day_03_small.txt"))
    print(part_2("data/day_03.txt"))
