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

        c2n = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

        result = 0
        current_position = "r"
        for next_position in inp[0]:
            diff = c2n[next_position] - c2n[current_position]
            result += diff if diff > 0 else 6 + diff
            current_position = next_position

        return result


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=True)
