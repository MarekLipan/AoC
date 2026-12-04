"""
Solution for the day's puzzle
"""

import os
from itertools import combinations_with_replacement
from typing import List

from utils.solver import Solver


class TodaySolver(Solver):
    """
    Contains input and solution for today
    """

    def solution(self, inp: List[str]):
        """Placeholder for the solution function"""

        result = 0

        for line in inp:
            line_len = len(line)
            unique_chars = set()
            for c in line:
                if c != "?":
                    unique_chars.add(c)

            if len(unique_chars) <= 1:
                result += 1
                continue

            prev_candidates = [""]
            candidates = []
            for i in line:
                for c in prev_candidates:
                    if i == "?":
                        for unique_c in unique_chars:
                            candidates.append(c + unique_c)
                    else:
                        candidates.append(c + i)

                # test if one of the candidate patterns work
                for c in candidates:
                    div, mod = divmod(line_len, len(c))
                    projected_c = c * div + c[:mod]
                    found_pattern = True
                    for j in range(len(line)):
                        if line[j] != "?" and line[j] != projected_c[j]:
                            found_pattern = False
                            break
                    if found_pattern == True:
                        result += len(c)
                        break

                if found_pattern:
                    break
                else:
                    prev_candidates = candidates
                    candidates = []

        return result


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=True)
