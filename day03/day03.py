"""Day 03 https://adventofcode.com/2026/day/3"""

import readfile
from itertools import combinations


def day_03_count_square_part1(grid: list[str]) -> int:
    nb_squares = 0
    height = len(grid)
    width = len(grid[0])

    for row in range(height):
        for col in range(width):
            if grid[row][col] == "#":  # Top left corner of a square
                max_size = min(height - 1 - row, width - 1 - col)
                # Check the rest of the line to get a '#' to the right
                for size in range(1, max_size + 1):
                    if (
                            grid[row][col + size] == "#"  # top right corner
                            and grid[row + size][col] == "#"  # bottom left corner
                            and grid[row + size][col + size] == "#"  # bottom right corner
                    ):
                        nb_squares += 1
    return nb_squares


def day_03_count_square_part2(grid: list[str]) -> int:
    height = len(grid)
    width = len(grid[0])
    nb_squares = 0
    hashes = {
        (r, c)
        for r in range(height)
        for c in range(width)
        if grid[r][c] == "#"
    }
    founded_squares: set[frozenset[tuple[int, int]]] = set()

    for firsttree, secondtree in combinations(hashes, 2):
        rowdiff = secondtree[0] - firsttree[0]
        coldiff = secondtree[1] - firsttree[1]
        for perpendicular in ((-coldiff, rowdiff), (coldiff, -rowdiff)):
            checkrow, checkcol = perpendicular
            thirdtree = (firsttree[0] + checkrow, firsttree[1] + checkcol)
            fourthtree = (secondtree[0] + checkrow, secondtree[1] + checkcol)
            if thirdtree in hashes and fourthtree in hashes:
                # Found 3rd and 4th trees in the hashes map put it in the set of founded squares (immutable so we can't have duplicates)
                founded_squares.add(frozenset([firsttree, secondtree, thirdtree, fourthtree]))
    return len(founded_squares)


def solve_day03_part1(testing=False):
    """
    Day 03 solver for part 1
    :param testing: bool
    """
    reading = readfile.Readfile('03', testing)
    lines = reading.readfile()
    result_part1 = day_03_count_square_part1(lines)
    # Output solutions for part 1
    print("Day 3 part 1 : ", result_part1)


def solve_day03_part2(testing=False):
    """
    Day 03 solver for part 2
    :param testing: bool
    """
    reading = readfile.Readfile('03', testing)
    lines = reading.readfile()
    result_part2 = day_03_count_square_part2(lines)
    # Output solutions for part 2
    print("Day 3 part 2 : ", result_part2)


if __name__ == '__main__':
    solve_day03_part1()
    solve_day03_part2()