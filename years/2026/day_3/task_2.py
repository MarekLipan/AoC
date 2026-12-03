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

        for i, line in enumerate(inp):
            for j, e in enumerate(line):
                if e == "#":
                    unordered_tree_positions.add((i, j))

        tree_total = 0
        while unordered_tree_positions:
            a = unordered_tree_positions.pop()
            y1, x1 = a
            for b in unordered_tree_positions:
                # adjacent vertices
                y2, x2 = b
                delta_x = x2 - x1
                delta_y = y2 - y1
                # case 1
                c = (y2 + delta_x, x2 - delta_y)
                d = (y1 + delta_x, x1 - delta_y)
                if c in unordered_tree_positions and d in unordered_tree_positions:
                    tree_total += 1
                # second option
                c = (y2 - delta_x, x2 + delta_y)
                d = (y1 - delta_x, x1 + delta_y)
                if c in unordered_tree_positions and d in unordered_tree_positions:
                    tree_total += 1

                # opposite vertices
                y3, x3 = b
                c = ((y1 + y3) / 2 + (x3 - x1) / 2, (x1 + x3) / 2 - (y3 - y1) / 2)
                d = ((y1 + y3) / 2 - (x3 - x1) / 2, (x1 + x3) / 2 + (y3 - y1) / 2)
                if c in unordered_tree_positions and d in unordered_tree_positions:
                    tree_total += 1

        return int(tree_total / 3)


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=True)
