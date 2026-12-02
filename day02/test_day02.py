"""
Testing output from day02_part1 solver_day02
"""

import sys
from io import StringIO
from unittest import TestCase

from day02.day02 import solve_day02_part1, solve_day02_part2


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

        # Call solver_day02_part1 with testing=True
        # Get the captured output
        # Program roygbv
        solve_day02_part1(True, "obbvb")
        output = captured_output.getvalue().strip()
        self.assertEqual('Day 2 part 1 :  16', output)
        # Program roygbv
        captured_output.truncate(0)
        captured_output.seek(0)
        solve_day02_part1(True, "roygbv")
        output = captured_output.getvalue().strip()
        self.assertEqual('Day 2 part 1 :  11', output)
        # Program vbgyor
        captured_output.truncate(0)
        captured_output.seek(0)
        solve_day02_part1(True, "vbgyor")
        output = captured_output.getvalue().strip()
        self.assertEqual('Day 2 part 1 :  30', output)
        # Program vvvvvv
        captured_output.truncate(0)
        captured_output.seek(0)
        solve_day02_part1(True, "vvvvvv")
        output = captured_output.getvalue().strip()
        self.assertEqual('Day 2 part 1 :  35', output)

    def test_solver_day02_part2(self):
        """
        Testing output from day02_part2 solver_day02
        """
        # Redirect standard output to a buffer
        captured_output = StringIO()
        sys.stdout = captured_output

        # Call solver_day02_part2 with testing=True
        # Get the captured output
        # Program roygbv
        solve_day02_part2(True, "rybryb")
        output = captured_output.getvalue().strip()
        self.assertEqual('Day 2 part 2 :  32', output)
        # Program roygbv
        captured_output.truncate(0)
        captured_output.seek(0)
        solve_day02_part2(True, "vrvbvg")
        output = captured_output.getvalue().strip()
        self.assertEqual('Day 2 part 2 :  33', output)
        # Program vbgyor
        captured_output.truncate(0)
        captured_output.seek(0)
        solve_day02_part2(True, "groovyyoyo")
        output = captured_output.getvalue().strip()
        self.assertEqual('Day 2 part 2 :  55', output)
        # Program vvvvvv
        captured_output.truncate(0)
        captured_output.seek(0)
        solve_day02_part2(True, "roygbvroygbvroygbv")
        output = captured_output.getvalue().strip()
        self.assertEqual('Day 2 part 2 :  103', output)
