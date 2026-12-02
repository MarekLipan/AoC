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

        result = 0
        for i in inp:
            secret_number = int(i)

            for _ in range(2000):
                # turn into next secret number
                number = secret_number * 64
                secret_number = number ^ secret_number
                secret_number = secret_number % 16777216

                number = secret_number // 32
                secret_number = number ^ secret_number
                secret_number = secret_number % 16777216

                number = secret_number * 2048
                secret_number = number ^ secret_number
                secret_number = secret_number % 16777216

            result += secret_number

        return result


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=True)
