"""
Solution for the day's puzzle
"""

import os
from math import remainder
from typing import List

from utils.solver import Solver


class TodaySolver(Solver):
    """
    Contains input and solution for today
    """

    def solution(self, inp: List[str]):
        """Placeholder for the solution function"""

        line = "".join(inp)
        L = len(line)

        for pattern_len in range(2, L):
            div, mod = divmod(L, pattern_len)
            broken_pattern = False
            for i in range(pattern_len):
                already_found_c = None
                for j in range(div):
                    new_c = line[j * pattern_len + i]
                    if new_c == "?":
                        continue
                    elif already_found_c:
                        if already_found_c == new_c:
                            continue
                        else:
                            broken_pattern = True
                            break
                    else:
                        already_found_c = new_c

                # check remainder
                if i < mod:
                    new_c = line[div * pattern_len + i]
                    if new_c == "?":
                        continue
                    elif already_found_c:
                        if already_found_c == new_c:
                            continue
                        else:
                            broken_pattern = True
                            break
                    else:
                        already_found_c = new_c

                if broken_pattern:
                    break
            if not broken_pattern:
                return pattern_len


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=True)
