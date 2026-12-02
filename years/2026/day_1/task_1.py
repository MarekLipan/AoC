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

        # find the 3 most common element
        result = 1

        for _ in range(3):
            most_common, most_common_count = 0, 0
            for e, count in count_map.items():
                if count > most_common_count:
                    most_common = e
                    most_common_count = count
            result *= most_common
            count_map.pop(most_common)

        return result


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=True)
