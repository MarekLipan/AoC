"""
Solution for the day's puzzle
"""

import os
from typing import List

from utils.solver import Solver


class TodaySolver(Solver):
    """
    Contains input and solution for today
    """

    def solution(self, inp: List[str]):
        """Placeholder for the solution function"""

        string = inp[0].split(": ")[1]
        password_start = int(inp[1].split(": ")[1])
        password_length = int(inp[2].split(": ")[1])

        i = 1
        while password_start + password_length > len(string):
            sub_string = string[i - 1 : int(2 * i - 1)]
            string += sub_string[::-1]
            i += 1

        return string[password_start - 1 : password_start + password_length - 1]


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=True)
