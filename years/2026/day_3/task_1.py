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

        unordered_tree_positions = set()
        ordered_tree_positions = {}

        for i, line in enumerate(inp):
            ordered_tree_positions[i] = []
            for j, e in enumerate(line):
                if e == "#":
                    unordered_tree_positions.add((i, j))
                    ordered_tree_positions[i].append(j)

        total_trees = 0

        for i_top, tree_line in ordered_tree_positions.items():
            for k, j_left in enumerate(tree_line[:-1]):
                for j_right in tree_line[k + 1 :]:
                    side_len = j_right - j_left
                    i_bot = i_top - side_len
                    if (i_bot, j_left) in unordered_tree_positions and (
                        i_bot,
                        j_right,
                    ) in unordered_tree_positions:
                        total_trees += 1

        return total_trees


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=True)
