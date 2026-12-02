"""Day 02 https://adventofcode.com/2026/day/2"""

import readfile

pattern = "roygbv"


def read_program(testing: bool, program_test: str) -> str:
    if program_test:
        return program_test

    reading = readfile.Readfile('02_part1_2', testing)
    return reading.readline_in_file().strip()


def calculate_moves(program: str) -> int:
    result_part1 = 0
    pattern_index = 0  # Begin at the first R
    for char in program:
        move = 0
        while pattern[pattern_index] != char:
            pattern_index += 1
            pattern_index %= len(pattern)
            move += 1
        if move == 0:
            move = len(pattern)
        result_part1 += move
    return result_part1


def solve_day02_part1(testing=False, programtest=""):
    """
    Day 02 solver for part 1
    :param testing: bool
    :param programtest: str
    """
    program = read_program(testing, programtest)
    result_part1 = calculate_moves(program)
    # Output solutions for part 1
    print("Day 2 part 1 : ", result_part1)


def solve_day02_part2(testing=False, programtest=""):
    program = read_program(testing, programtest)
    custom_order = pattern[0] + pattern[:0:-1]  # Reverse the pattern except for "r" in "rvbgyo"
    programordered = "".join(sorted(program, key=custom_order.find))
    result_part2 = calculate_moves(programordered)
    print("Day 2 part 2 : ", result_part2)


if __name__ == '__main__':
    solve_day02_part1()
    solve_day02_part2()
