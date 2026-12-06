from collections import defaultdict


def parse_input(input_fname: str) -> dict[int, list[int]]:
    """ """
    neighbors = defaultdict(list)
    with open(input_fname, "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            key, values = line.split("-")
            key = int(key.strip())
            values = [int(v.strip()) for v in values.split(",")]
            for v in values:
                neighbors[key].append(v)
                neighbors[v].append(key)

    return neighbors


def part_1(neighbors: dict[int, list[int]]) -> int:
    """ """
    visited = defaultdict(bool)
    grid_sz = int(len(neighbors) ** 0.5)
    print(grid_sz)
    grid = [[0] * grid_sz for _ in range(grid_sz)]

    for k in neighbors.keys():
        if len(neighbors[k]) == 2:
            grid[0][0] = k
            break

    visited[grid[0][0]] = True
    grid[0][1] = neighbors[grid[0][0]][0]
    grid[1][0] = neighbors[grid[0][0]][1]
    visited[grid[0][1]] = True
    visited[grid[1][0]] = True
    grid[1][1] = [
        x
        for x in set(neighbors[grid[0][1]]).intersection(set(neighbors[grid[1][0]]))
        if not visited[x]
    ][0]
    visited[grid[1][1]] = True

    for i in range(2, grid_sz):
        grid[0][i] = [x for x in neighbors[grid[0][i - 1]] if not visited[x]][0]
        visited[grid[0][i]] = True
        common_neighbors = [
            x
            for x in set(neighbors[grid[0][i]]).intersection(
                set(neighbors[grid[1][i - 1]])
            )
            if not visited[x]
        ]
        grid[1][i] = common_neighbors[0] if common_neighbors else -1
        # print(1, i, neighbors[grid[1][i - 1]], common_neighbors)
        if grid[1][i] == -1:
            break
        visited[grid[1][i]] = True

    for row in range(2, grid_sz):
        for col in range(0, grid_sz):
            if col == 0:
                grid[row][col] = [
                    x for x in neighbors[grid[row - 1][col]] if not visited[x]
                ][0]
                visited[grid[row][col]] = True
            else:
                grid[row][col] = [
                    x
                    for x in set(neighbors[grid[row][col - 1]]).intersection(
                        set(neighbors[grid[row - 1][col]])
                    )
                    if not visited[x]
                ][0]
            visited[grid[row][col]] = True

    print_grid(grid)
    return grid[grid_sz // 2][grid_sz // 2]


def print_grid(grid: list[list[int]]) -> None:
    """ """
    for row in grid:
        print(" ".join(f"{x: >4}" for x in row))

    for r in range(len(grid)):
        for c in range(len(grid[r])):
            if grid[r][c] in (1, 2, 3, 2026):
                print(f"({r}, {c}) -- {grid[r][c]}")


if __name__ == "__main__":
    input_fname = "data/day_06.txt"
    neighbors = parse_input(input_fname)

    print(list(sorted(neighbors.keys())))
    print(part_1(neighbors))

    # part 2 pen and paper...
    # printed the coords with print_grid from part 1
    # then figured out it's 60 - row, 66 - col.
