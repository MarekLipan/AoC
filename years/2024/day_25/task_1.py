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

        keys = []
        locks = []
        key_or_lock = []
        for l in inp:
            if l == "":
                heights = [0, 0, 0, 0, 0]

                for row in key_or_lock:
                    for j, c in enumerate(row):
                        if c == "#":
                            heights[j] += 1
                if key_or_lock[0] == "#####":
                    locks.append(heights)
                else:
                    keys.append(heights)
                key_or_lock = []

                continue

            key_or_lock.append(l)

        # add the last key or lock
        heights = [0, 0, 0, 0, 0]
        for row in key_or_lock:
            for j, c in enumerate(row):
                if c == "#":
                    heights[j] += 1
        if key_or_lock[0] == "#####":
            locks.append(heights)
        else:
            keys.append(heights)

        # iterate over all possible pairs of keys and locks
        result = 0

        for key in keys:
            for lock in locks:
                combination = [key[k] + lock[k] for k in range(5)]
                if max(combination) <= 7:
                    result += 1

        return result


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=True)
