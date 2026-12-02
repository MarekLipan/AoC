"""
Solution for the day's puzzle
"""

import os
from typing import List
from utils.solver import Solver
from tqdm import tqdm
import pdb


class TodaySolver(Solver):
    """
    Contains input and solution for today
    """

    @staticmethod
    def combine_patterns(
        target: str,
        current: str,
        pool: List[str],
        checked_patterns: dict,
    ) -> bool:
        if current == target:
            return 1
        if current in checked_patterns:
            return checked_patterns[current]
        checked_patterns[current] = 0

        if len(current) >= len(target):
            return 0

        for new in pool:
            if target.startswith(current + new):
                checked_patterns[current] += TodaySolver.combine_patterns(
                    target, current + new, pool, checked_patterns
                )
        return checked_patterns[current]

    def solution(self, inp: List[str]):
        """Placeholder for the solution function"""

        break_point = inp.index("")
        pool = inp[:break_point][0].split(", ")
        designs = inp[break_point + 1 :]

        result = 0
        for d in tqdm(designs):
            result += TodaySolver.combine_patterns(d, "", pool, {})

        return result


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=True, solve_test_task=False)
