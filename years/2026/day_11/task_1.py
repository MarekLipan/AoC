"""
Solution for the day's puzzle
"""

import os
import re
from typing import List

from utils.solver import Solver


class TodaySolver(Solver):
    """
    Contains input and solution for today
    """

    def solution(self, inp: List[str]):
        """Placeholder for the solution function"""

        expressions = []
        for line in inp:
            expressions.append(line.split(" = ")[1])

        acc = 85367022789087
        acc = 2424222

        for e in expressions:
            if "if" in e:
                acc = eval(e + " else acc")
            else:
                acc = eval(e)

        return acc


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=True, solve_test_task=False)
