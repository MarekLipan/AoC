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

    @staticmethod
    def combine_patterns(
        target: str,
        current: str,
        pool: List[str],
    ) -> bool:
        if current == target:
            return True
        if len(current) >= len(target):
            return False

        for p in pool:
            if target.startswith(current + p):
                if TodaySolver.combine_patterns(target, current + p, pool):
                    return True
        return False

    def solution(self, inp: List[str]):
        """Placeholder for the solution function"""

        break_point = inp.index("")
        pool = inp[:break_point][0].split(", ")
        designs = inp[break_point + 1 :]

        result = 0
        for d in designs:
            result += TodaySolver.combine_patterns(d, "", pool)

        return result


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=True)
