"""Day 05 https://adventofcode.com/2026/day/5"""
from itertools import combinations, islice

import readfile
from collections import deque


def calculate(value: int, button: str) -> int:
    """
    Calculate the result of the operation
    :param value: value
    :param button: button to press
    :return: int
    """
    if button == 'bksp':
        if value >= 10:
            return int(str(value)[:-1])
        else:
            return 0
    if button == 'oct':
        return int(oct(value)[2:])
    if '->' in button:
        num1, num2 = button.split('->')
        return int(str(value).replace(num1, num2))
    if button.startswith('*'):
        return value * int(button[1:])
    if button.startswith('/'):
        return value // int(button[1:])
    return int(str(value) + button)


def process_buttons(buttons, part2=False):
    """
    Process the buttons and calculate the result
    :param buttons: list of buttons
    :param part2: if it's part 2, we can use more than 3 buttons
    :return:
    """
    process_result = 0
    queue = deque([(0, 0)])
    already_visited = {0}
    while queue:
        value, index = queue.popleft()
        if part2 == False and index >= 3:
            continue
        for button in buttons:
            new_value = calculate(value, button)
            if new_value in already_visited or (part2 == True and new_value > 9999):
                continue
            already_visited.add(new_value)
            queue.append((new_value, index + 1))
            process_result += new_value
    return sum(already_visited)


def solve_day05_part1():
    """
    Day 05 solver for part 1
    """
    chartoremove = str.maketrans("[]", "  ")
    reading = readfile.Readfile('05')
    lines = reading.readline_in_file()
    buttons = lines.translate(chartoremove).split()

    testing_buttons = '[9] [*9] [/2] [1->9] [oct] [bksp]'.translate(chartoremove).split()
    assert process_buttons(testing_buttons) == 4268

    result_part1 = process_buttons(buttons)
    # Output solutions for part 1
    print("Day 5 part 1 : ", result_part1)


def solve_day05_part2():
    """
    Day 05 solver for part 2
    """
    chartoremove = str.maketrans("[]", "  ")
    reading = readfile.Readfile('05')
    lines = reading.readline_in_file()
    buttons = lines.translate(chartoremove).split()

    testing_buttons = '[9] [*9] [/2] [1->9] [oct] [bksp]'.translate(chartoremove).split()
    assert process_buttons(testing_buttons, part2=True) == 35332647

    result_part2 = process_buttons(buttons, part2=True)
    # Output solutions for part 2
    print("Day 5 part 2 : ", result_part2)


if __name__ == '__main__':
    # solve_day05_part1()
    solve_day05_part2()
