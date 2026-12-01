"""Day 01 https://adventofcode.com/2025/day/1"""

import readfile2026
from collections import Counter


def sort_lines_by_frequency(lines, sortorder='desc', number_to_return=3):
    """
    Sort list a based on frequency (highest frequency first)
    :param lines: list
    :param sortorder: str
    :param number_to_return: int
    :return: sorted list
    """
    # Count frequency of each lines
    freq = Counter(lines)
    # Remove empty string from frequency dictionary if present
    del freq['']
    # Sort list a based on frequency (highest frequency first)
    sorted(lines, key=lambda x: -freq[x])
    most_common = freq.most_common()
    return most_common[0:3] if sortorder == 'desc' else most_common[:-number_to_return - 1:-1]


def solve_day01_part1(testing=False):
    """
    Day 01 solver for part 1
    :param testing: bool
    """
    reading = readfile2026.Readfile2026('01_part1', testing)
    lines = reading.readfile()
    result_part1 = 1
    three_most_common = sort_lines_by_frequency(lines, 'desc')
    for index in range(len(three_most_common)):
        result_part1 *= int(three_most_common[index][0])

    # Output solutions for part 1
    print("Day 1 part 1 : ", result_part1)


def solve_day01_part2(testing=False):
    """
    Day 01 solver for part 2
    :param testing: bool
    """
    reading = readfile2026.Readfile2026('01_part2', testing)
    lines = reading.readfile()
    result_part2 = 1
    three_least_common = sort_lines_by_frequency(lines, 'asc')
    for index in range(len(three_least_common)):
        result_part2 *= int(three_least_common[index][0])

    # Output solutions for part 2
    print("Day 1 part 2 : ", result_part2)


if __name__ == '__main__':
    solve_day01_part1()
    solve_day01_part2()
