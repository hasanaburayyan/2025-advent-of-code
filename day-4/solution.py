def part_1():
    grid = generate_grid()
    accessible_count = 0

    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] == "@":
                empty_spaces_count = 0
                directions = [(i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1), (i - 1, j - 1), (i - 1, j + 1),
                              (i + 1, j - 1), (i + 1, j + 1)]

                for direction in directions:
                    k = direction[0]
                    l = direction[1]
                    if k < 0 or l < 0 or k >= len(grid) or l >= len(grid[i]):
                        empty_spaces_count += 1
                        continue

                    if grid[k][l] == ".":
                        empty_spaces_count += 1

                    if empty_spaces_count > 4:
                        break

                if empty_spaces_count > 4:
                    accessible_count += 1
    print(accessible_count)


def part_2():
    grid = generate_grid()
    result = remove_paper_towels(grid)
    total = result["removed"]
    while result["removed"] != 0:
      result = remove_paper_towels(result["grid"])
      total += result["removed"]
    print(total)


def remove_paper_towels(grid):
    accessible_count = 0

    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] == "@":
                empty_spaces_count = 0
                directions = [(i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1), (i - 1, j - 1), (i - 1, j + 1),
                              (i + 1, j - 1), (i + 1, j + 1)]

                for direction in directions:
                    k = direction[0]
                    l = direction[1]
                    if k < 0 or l < 0 or k >= len(grid) or l >= len(grid[i]):
                        empty_spaces_count += 1
                        continue

                    if grid[k][l] == ".":
                        empty_spaces_count += 1

                    if empty_spaces_count > 4:
                        break

                if empty_spaces_count > 4:
                    accessible_count += 1
                    grid[i][j] = "."

    return {"grid": grid, "removed": accessible_count}


def generate_grid():
    grid = []

    with open("input.txt", "r") as file:
        for line in file:
            clean_line = line.strip()
            row = []
            for char in clean_line:
                row.append(char)
            grid.append(row)
    return grid


if __name__ == "__main__":
    # part_1()
    part_2()
