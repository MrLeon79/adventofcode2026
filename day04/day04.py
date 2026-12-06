"""Day 04 https://adventofcode.com/2026/day/4"""
import readfile
from itertools import combinations
from collections import Counter
import re


def day_04_count_part1(listtosolve):
    count = 0
    for tosolve in listtosolve:
        simplecase = Counter(tosolve)
        del simplecase['?']
        if (len(simplecase) == 0) or (len(simplecase) == 1):
            count += 1
            continue
        nb_letters = len(tosolve)
        allowed_letters = list("roygbv")
        allowed = set("roygbv")

        default_letter = allowed_letters[0]

        # Test pattern lengths from 1 up to n (finds minimum length first)
        for length in range(1, nb_letters + 1):
            pattern = []
            is_valid = True

            for i in range(length):
                # Collect all non-'?' characters that fall into slot i across repetitions
                fixed_chars = {tosolve[j] for j in range(i, nb_letters, length) if tosolve[j] != '?'}

                if len(fixed_chars) > 1:
                    is_valid = False
                    break
                elif len(fixed_chars) == 1:
                    char = fixed_chars.pop()
                    if char not in allowed:
                        is_valid = False
                        break
                    pattern.append(char)
                else:
                    pattern.append(default_letter)

            if is_valid:
                count += len(pattern)
                break

    return count


def solve_day04_part1(testing=False):
    """
    Day 04 solver for part 1
    :param testing: bool
    """
    reading = readfile.Readfile('04', testing)
    lines = reading.readfile()
    result_part1 = day_04_count_part1(lines)
    # Output solutions for part 1
    print("Day 4 part 1 : ", result_part1)

def solve_day04_part2(testing=False):
    """
    Day 04 solver for part 2
    :param testing: bool
    """
    reading = readfile.Readfile('04', testing)
    lines = reading.readfile()
    result_part2 = day_04_count_part1([''.join(lines)])
    # Output solutions for part 2
    print("Day 4 part 2 : ", result_part2)


if __name__ == '__main__':
    solve_day04_part1()
    solve_day04_part2()
