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

        directions = []
        amounts = []
        for l in inp:
            directions.append(l[0])
            amounts.append(int(l[1:]))

        current_position = 50
        max_position = 99

        result = 0

        for d, a in zip(directions, amounts):
            if d == "R":
                result += (current_position + a) // 100
                current_position = (current_position + a) % (max_position + 1)
            else:
                new_position = (current_position - a) % (max_position + 1)
                result += abs((current_position - a) // 100)
                if current_position == 0:
                    result -= 1
                if new_position == 0:
                    result += 1
                current_position = new_position

        return result


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=True)
