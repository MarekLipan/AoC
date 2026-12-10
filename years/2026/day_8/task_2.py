"""
Solution for the day's puzzle
"""

import math
import os
from typing import List

from utils.solver import Solver


class TodaySolver(Solver):
    """
    Contains input and solution for today
    """

    def solution(self, inp: List[str]):
        """Placeholder for the solution function"""

        seed = inp[0].split(": ")[1]
        password_start = int(inp[1].split(": ")[1]) + 100000000000000
        password_length = int(inp[2].split(": ")[1])
        password = ""

        for i in range(password_length):
            psw_position = password_start + i

            while psw_position > len(seed):
                # find for which n it reaches the necessary length of string
                c = 2 * len(seed) - 2 * psw_position
                n = math.ceil((-1 + math.sqrt(1 - 4 * c)) / (2))

                # how many position remaining from psw position to end of the string
                diff = int(((n + 1) * n) / 2 + len(seed)) - psw_position

                # psw_position position is identical and can be reduced down to the following
                psw_position = n + diff

            password += seed[psw_position - 1]

        return password


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=True)
