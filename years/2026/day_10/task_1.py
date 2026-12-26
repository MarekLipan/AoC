"""
Solution for the day's puzzle
"""

import os
from collections import deque
from typing import List

from utils.solver import Solver


class TodaySolver(Solver):
    """
    Contains input and solution for today
    """

    def solution(self, inp: List[str]):
        """Placeholder for the solution function"""

        fields = [[]]
        robots_starting_pos = []
        shelter_pos = set()

        field_index = 0

        for line in inp:
            if line == "":
                fields.append([])
                field_index += 1
            else:
                fields[field_index].append(list(line))

        instructions_totals = [0 for _ in range(field_index + 1)]

        for f_ind, f in enumerate(fields):
            for line_ind, line in enumerate(f):
                for p_ind, p in enumerate(line):
                    if p == "@":
                        robots_starting_pos.append((f_ind, line_ind, p_ind))
                    elif p == "S":
                        shelter_pos.add((f_ind, line_ind, p_ind))

        for f, m, n in robots_starting_pos:
            queue = deque([])
            fields[f][m][n] = 0
            while (f, m, n) not in shelter_pos:
                for _, m_next, n_next in [
                    (f, m - 1, n),
                    (f, m + 1, n),
                    (f, m, n - 1),
                    (f, m, n + 1),
                ]:
                    if fields[f][m_next][n_next] in {".", "S"}:
                        fields[f][m_next][n_next] = fields[f][m][n] + 1
                        queue.append((f, m_next, n_next))

                f, m, n = queue.popleft()
            instructions_totals[f] += fields[f][m][n]

        result = 1
        for i in instructions_totals:
            result *= i

        return result


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=True)
