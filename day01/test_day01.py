"""
Testing output from day01_part1 solver_day01
"""

import sys
from io import StringIO
from unittest import TestCase

from day01.day01 import solve_day01_part1, solve_day01_part2


class Test(TestCase):
    """
    Test case
    """

    def test_solver_day01_part1(self):
        """
        Testing output from day01_part1 solver_day01
        """
        # Redirect standard output to a buffer
        captured_output = StringIO()
        sys.stdout = captured_output

        # Call solver_day01_part1 with testing=True
        solve_day01_part1(True)
        # Get the captured output
        output = captured_output.getvalue().strip()
        self.assertEqual('Day 1 part 1 :  186276', output)

    def test_solver_day01_part2(self):
        """
        Testing output from day01_part2 solver_day02
        """
        # Redirect standard output to a buffer
        captured_output = StringIO()
        sys.stdout = captured_output

        # Call solver_day01_part1 with testing=True
        solve_day01_part2(True)
        # Get the captured output
        output = captured_output.getvalue().strip()
        self.assertEqual('Day 1 part 2 :  193050', output)
