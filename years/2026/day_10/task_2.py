"""
Solution for the day's puzzle
"""

import heapq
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
        # valuate fields
        distance_fields = [[]]
        shelter_pos = []

        field_index = 0

        for line in inp:
            if line == "":
                distance_fields.append([])
                field_index += 1
            else:
                distance_fields[field_index].append(list(line))

        instructions_totals = [0 for _ in range(field_index + 1)]

        for f_ind, f in enumerate(distance_fields):
            for line_ind, line in enumerate(f):
                for p_ind, p in enumerate(line):
                    if p == "S":
                        shelter_pos.append((f_ind, line_ind, p_ind))

        for f, m, n in shelter_pos:
            queue = deque([(f, m, n)])
            distance_fields[f][m][n] = 0
            while queue:
                f, m, n = queue.popleft()
                for _, m_next, n_next in [
                    (f, m - 1, n),
                    (f, m + 1, n),
                    (f, m, n - 1),
                    (f, m, n + 1),
                ]:
                    if distance_fields[f][m_next][n_next] in {".", "@"}:
                        distance_fields[f][m_next][n_next] = (
                            distance_fields[f][m][n] + 1
                        )
                        queue.append((f, m_next, n_next))

        # main solution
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

        for f_ind in range(field_index + 1):
            group_visited_positions = {}
            group_current_pos = tuple(
                [(m, n) for f, m, n in robots_starting_pos if f == f_ind]
            )
            group_current_pos = tuple(sorted(group_current_pos, key=lambda x: x[1]))
            group_shelter_pos = tuple([(m, n) for f, m, n in shelter_pos if f == f_ind])
            group_shelter_pos = tuple(sorted(group_shelter_pos, key=lambda x: x[1]))

            heap = []
            instr_count = 0
            group_visited_positions[group_current_pos] = instr_count

            while group_current_pos != group_shelter_pos:
                all_group_next_positions = []
                # up
                group_next_pos = []
                for m, n in group_current_pos:
                    if fields[f_ind][m - 1][n] in {".", "S", "@"}:
                        group_next_pos.append((m - 1, n))
                    else:
                        group_next_pos.append((m, n))

                all_group_next_positions.append(tuple(group_next_pos))
                # down
                group_next_pos = []
                for m, n in group_current_pos:
                    if fields[f_ind][m + 1][n] in {".", "S", "@"}:
                        group_next_pos.append((m + 1, n))
                    else:
                        group_next_pos.append((m, n))

                all_group_next_positions.append(tuple(group_next_pos))
                # left
                group_next_pos = []
                for m, n in group_current_pos:
                    if fields[f_ind][m][n - 1] in {".", "S", "@"}:
                        group_next_pos.append((m, n - 1))
                    else:
                        group_next_pos.append((m, n))

                all_group_next_positions.append(tuple(group_next_pos))
                # right
                group_next_pos = []
                for m, n in group_current_pos:
                    if fields[f_ind][m][n + 1] in {".", "S", "@"}:
                        group_next_pos.append((m, n + 1))
                    else:
                        group_next_pos.append((m, n))

                all_group_next_positions.append(tuple(group_next_pos))

                for group_next_pos in all_group_next_positions:
                    if (
                        group_next_pos not in group_visited_positions
                        or group_visited_positions[group_next_pos] > instr_count + 1
                    ):
                        group_visited_positions[group_next_pos] = instr_count + 1
                        remaining_dist = max(
                            [distance_fields[f_ind][m][n] for (m, n) in group_next_pos]
                        )
                        heapq.heappush(
                            heap, (instr_count + 1 + remaining_dist, group_next_pos)
                        )

                priority, group_current_pos = heapq.heappop(heap)
                remaining_dist = max(
                    [distance_fields[f_ind][m][n] for (m, n) in group_current_pos]
                )
                instr_count = priority - remaining_dist

            instructions_totals[f_ind] = instr_count

        result = 1
        for i in instructions_totals:
            result *= i

        return result


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=True)
