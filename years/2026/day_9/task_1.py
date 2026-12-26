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

        M = len(inp)
        N = len(inp[0])

        # transform to array
        inp = [list(line) for line in inp]

        # deduce what can be deduced
        unresolved_queue = deque()
        for m in range(M):
            for n in range(N):
                if inp[m][n] == ".":
                    unresolved_queue.append((m, n))

        q_len_before_deduction = 0
        q_len_after_deduction = len(unresolved_queue)

        while q_len_before_deduction != q_len_after_deduction:
            q_len_before_deduction = q_len_after_deduction
            for _ in range(q_len_before_deduction):
                m, n = unresolved_queue.popleft()

                connects_left = n > 0 and inp[m][n - 1] in {"-", "F", "L"}
                connects_right = n < N - 1 and inp[m][n + 1] in {"-", "7", "J"}
                connects_down = m < M - 1 and inp[m + 1][n] in {"|", "L", "J"}
                connects_top = m > 0 and inp[m - 1][n] in {"|", "F", "7"}

                does_not_connect_left = n == 0 or inp[m][n - 1] in {"#", "7", "J", "|"}
                does_not_connect_right = n == N - 1 or inp[m][n + 1] in {
                    "#",
                    "F",
                    "L",
                    "|",
                }
                does_not_connect_down = m == M - 1 or inp[m + 1][n] in {
                    "#",
                    "F",
                    "7",
                    "-",
                }
                does_not_connect_top = m == 0 or inp[m - 1][n] in {"#", "L", "J", "-"}

                if (
                    connects_left + connects_right + connects_down + connects_top
                ) < 2 and (
                    does_not_connect_left
                    + does_not_connect_right
                    + does_not_connect_down
                    + does_not_connect_top
                ) < 2:
                    unresolved_queue.append((m, n))
                    continue

                if (connects_left and connects_right) or (
                    does_not_connect_down and does_not_connect_top
                ):
                    inp[m][n] = "-"
                elif (connects_left and connects_down) or (
                    does_not_connect_right and does_not_connect_top
                ):
                    inp[m][n] = "7"
                elif (connects_left and connects_top) or (
                    does_not_connect_right and does_not_connect_down
                ):
                    inp[m][n] = "J"
                elif (connects_right and connects_down) or (
                    does_not_connect_left and does_not_connect_top
                ):
                    inp[m][n] = "F"
                elif (connects_right and connects_top) or (
                    does_not_connect_left and does_not_connect_down
                ):
                    inp[m][n] = "L"
                elif (connects_down and connects_top) or (
                    does_not_connect_left and does_not_connect_right
                ):
                    inp[m][n] = "|"

            q_len_after_deduction = len(unresolved_queue)

        # how much time to print
        multipliers = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

        result = 0
        for m in range(M):
            for n in range(N):
                tile = inp[m][n]
                if tile in multipliers:
                    result += multipliers[tile] * (1 + m + 1000 * n)

        for line in inp:
            print("".join(line))

        return result


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=True)
