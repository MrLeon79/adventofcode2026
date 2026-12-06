"""
Testing output from day04_part1 solver_day04
"""

import sys
from io import StringIO
from unittest import TestCase

from day04.day04 import day_04_count_part1


class Test(TestCase):
    """
    Test case
    """

    def test_solver_day04_part1(self):
        """
        Testing day_04_count_part1
        """
        listtosolve = [
            "rgbrgbrgbr",
            "?rv",
            "o??v???y",
            "??bg?v??",
            "??b?????",
            "???"
        ]
        result_part1 = day_04_count_part1(listtosolve)
        self.assertEqual(16, result_part1)

    def test_solver_day04_part2(self):
        """
        Testing day_04_count_square_part2
        """
        listtosolve = [
            "rro??",
            "?g",
            "?g???",
            "??r?????",
            "??g?",
            "??",
            "yy?v?o",
            "???v",
            "b?g??",
            "?y??v?or",
            "????r?o",
            "??",
            "?????",
            "?r??v?r",
        ]
        result_part2 = day_04_count_part1([''.join(listtosolve)])
        self.assertEqual(16, result_part2)
