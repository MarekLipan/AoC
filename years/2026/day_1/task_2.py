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

        count_map = {}
        for i in inp:
            if int(i) not in count_map:
                count_map[int(i)] = 1
            else:
                count_map[int(i)] += 1

        sorted_list = sorted(count_map.items(), key=lambda item: item[1])

        result = sorted_list[0][0] * sorted_list[1][0] * sorted_list[2][0]

        return result


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=True)
