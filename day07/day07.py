"""Day 07 https://adventofcode.com/2026/day/7"""
import readfile


def search_location(start, all_locations):
    line = all_locations.get(start)
    if "between" in line:  # 'between F and C'
        plot1, plot2 = line.replace("between ", "").split(' and ')
        parent1 = search_location(plot1, all_locations)
        parent2 = search_location(plot2, all_locations)
        return (parent2[0] + parent1[0]) // 2, (parent2[1] + parent1[1]) // 2
    elif "at" in line:  # 'at 10606,13707'
        coordinates = line.replace("at ", "").split(',')
        return tuple(map(int, coordinates))
    else:  # -11,+55 from Y
        parts = line.split(" from ")
        dx, dy = map(int, parts[0].strip().split(','))
        plotparent = parts[1].strip()
        # search parent location
        parent = search_location(plotparent, all_locations)
        return parent[0] + dx, parent[1] + dy


def construct_all_locations(lines):
    instructions = {}
    for line in lines:
        key, instruction = line.split(" is ")
        instructions[key.strip()] = instruction.strip()
    return instructions


def solve_day07():
    """
    Day 07 solver for part 1
    """
    day07_example = [
        "A is at 10606,13707",
        "B is +17,-161 from A",
        "C is -91,+60 from D",
        "E is at 10379,13888",
        "G is +0,-0 from H",
        "SHOVEL is between F and C",
        "F is at 9960,13817",
        "D is between E and B"
    ]
    # A : 10606,13707
    # B : 10623,13546
    # C : 10410,13777
    # D : 10501,13717
    # E : 10379,13888
    # F : 9960,13817
    # SHOVEL : 10185,13797
    locations = construct_all_locations(day07_example)
    findmyshovel = search_location("D", locations)
    assert findmyshovel == (10501,13717)
    # assert findmyshovel == (10501, 13717)

    reading = readfile.Readfile('07')
    lines = reading.readfile()
    reallocations = construct_all_locations(lines)
    result_part1 = search_location("SHOVEL", reallocations)
    # result_part2 = search_location("X", reallocations)

    # Output solutions for part 1
    print("Day 6 part 1 : ", result_part1)
    # print("Day 6 part 2 : ", result_part2)


if __name__ == '__main__':
    solve_day07()
