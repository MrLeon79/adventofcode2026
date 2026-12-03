"""
Testing output from day03_part1 solver_day03
"""

import sys
from io import StringIO
from unittest import TestCase

from day03.day03 import day_03_count_square_part1, day_03_count_square_part2


class Test(TestCase):
    """
    Test case
    """

    def test_solver_day03_part1(self):
        """
        Testing day_03_count_square_part1
        """
        map1_1square = [
            "#...#",
            ".....",
            ".....",
            ".....",
            "#...#"
        ]
        map2_1square = [
            "#.###",
            ".##.#",
            "##.##",
            ".#.#.",
            ".##.#",
        ]
        map3_2squares = [
            "#...#..",
            ".......",
            "..#...#",
            ".......",
            "#...#..",
            ".......",
            "..#...#",
        ]
        map4_5squares = [
            "#.#.#",
            ".....",
            "#.#.#",
            ".....",
            "#.#.#"
        ]
        map5_30squares = [
            "#####",
            "#####",
            "#####",
            "#####",
            "#####",

        ]
        result_map1 = day_03_count_square_part1(map1_1square)
        self.assertEqual(1, result_map1)

        result_map2 = day_03_count_square_part1(map2_1square)
        self.assertEqual(1, result_map2)

        result_map3 = day_03_count_square_part1(map3_2squares)
        self.assertEqual(2, result_map3)

        result_map4 = day_03_count_square_part1(map4_5squares)
        self.assertEqual(5, result_map4)

        result_map5 = day_03_count_square_part1(map5_30squares)
        self.assertEqual(30, result_map5)

    def test_solver_day03_part2(self):
        """
        Testing day_03_count_square
        """
        map1_1square_rotated = [
            ".#...",
            "....#",
            ".....",
            "#....",
            "...#."
        ]
        map2_1square_rotated = [
            "....#..",
            ".......",
            "#......",
            ".......",
            "......#",
            ".......",
            "..#...."
        ]
        map3_6squares_rotated = [
            "..#....",
            "....#..",
            ".#....#",
            "...#...",
            "#....#.",
            "..#....",
            "....#..",
        ]
        map4_5squares_rotated = [
            "#.###",
            ".##.#",
            "##.##",
            ".#.#.",
            ".##.#"
        ]
        map5_196squares_rotated = [
            "#######",
            "#######",
            "#######",
            "#######",
            "#######",
            "#######",
            "#######",
        ]
        result_map1 = day_03_count_square_part2(map1_1square_rotated)
        self.assertEqual(1, result_map1)

        result_map2 = day_03_count_square_part2(map2_1square_rotated)
        self.assertEqual(1, result_map2)

        result_map3 = day_03_count_square_part2(map3_6squares_rotated)
        self.assertEqual(6, result_map3)

        result_map4 = day_03_count_square_part2(map4_5squares_rotated)
        self.assertEqual(5, result_map4)

        result_map5 = day_03_count_square_part2(map5_196squares_rotated)
        self.assertEqual(196, result_map5)