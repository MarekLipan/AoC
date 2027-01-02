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

        expressions = []
        for line in inp:
            expressions.append(line.split()[2:])

        intervals = [(2026, 2026)]

        expr_no = 1
        # import pdb

        while expressions:
            # pdb.set_trace()
            print(expressions)

            e = expressions.pop()

            print(f"expr_no: {expr_no}")
            print(f"{e}")
            expr_no += 1

            if e[0] == "acc":
                M = int(e[2])
            else:
                M = int(e[0])

            next_intervals = []
            for curr_min, curr_max in intervals:
                if len(e) == 3 and e[1] == "+":
                    next_intervals.append((curr_min - M, curr_max - M))
                elif len(e) == 3 and e[1] == "-":
                    curr_m_min = min(M - curr_min, M - curr_max)
                    curr_m_max = max(M - curr_min, M - curr_max)
                    next_intervals.append((curr_m_min, curr_m_max))
                elif len(e) == 7:
                    T = int(e[6])
                    if e[1] == "+" and e[5] == ">":
                        if curr_min <= T:
                            next_intervals.append((curr_min, min(curr_max, T)))
                        if curr_max - M > T:
                            next_intervals.append(
                                (max(curr_min - M, T + 1), curr_max - M)
                            )

                    elif e[1] == "+" and e[5] == "<":
                        if curr_max >= T:
                            next_intervals.append((max(curr_min, T), curr_max))
                        if curr_min - M < T:
                            next_intervals.append(
                                (curr_min - M, min(curr_max - M, T - 1))
                            )

                    elif e[1] == "-" and e[5] == ">":
                        if curr_min <= T:
                            next_intervals.append((curr_min, min(curr_max, T)))
                        curr_m_min = min(M - curr_min, M - curr_max)
                        curr_m_max = max(M - curr_min, M - curr_max)
                        if curr_m_max > T:
                            next_intervals.append((max(curr_m_min, T + 1), curr_m_max))

                    elif e[1] == "-" and e[5] == "<":
                        if curr_max >= T:
                            next_intervals.append((max(curr_min, T), curr_max))
                        curr_m_min = min(M - curr_min, M - curr_max)
                        curr_m_max = max(M - curr_min, M - curr_max)
                        if curr_m_min < T:
                            next_intervals.append((curr_m_min, min(curr_m_max, T - 1)))

            # unify intervals after every expression round
            intervals = []
            intervals_queue = deque(sorted(next_intervals))

            interval_min, interval_max = intervals_queue.popleft()

            while intervals_queue:
                next_interval_min, next_interval_max = intervals_queue.popleft()
                if interval_max + 1 < next_interval_min:
                    intervals.append((interval_min, interval_max))
                    interval_min = next_interval_min
                    interval_max = next_interval_max
                else:
                    interval_max = max(interval_max, next_interval_max)
            intervals.append((interval_min, interval_max))

        result = 0
        for interval_min, interval_max in intervals:
            result += interval_max - interval_min + 1

        return result


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=True, solve_test_task=True)
