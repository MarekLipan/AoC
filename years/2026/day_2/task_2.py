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

        counts = {"r": 0, "o": 0, "y": 0, "g": 0, "b": 0, "v": 0}

        for c in inp[0]:
            counts[c] += 1

        print(counts)

        result = (
            6 * counts["r"]
            + 6 * counts["v"]
            - 1
            + 6 * counts["b"]
            - 1
            + 6 * counts["g"]
            - 1
            + 6 * counts["y"]
            - 1
            + 6 * counts["o"]
            - 1
        )

        return result


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=True)
