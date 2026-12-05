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

        unique_numbers_reached = set()

        def backtrack(depth: int, current_number: int):
            unique_numbers_reached.add(current_number)

            if depth == 3:
                return

            # # [9]
            # backtrack(
            #     depth=depth + 1,
            #     current_number=9
            #     if current_number == 0
            #     else int(str(current_number) + "9"),
            # )

            # # [*9]
            # backtrack(depth=depth + 1, current_number=current_number * 9)

            # # [/2]
            # backtrack(depth=depth + 1, current_number=current_number // 2)

            # # [1->9]
            # backtrack(
            #     depth=depth + 1,
            #     current_number=int(str(current_number).replace("1", "9")),
            # )

            # # [oct]
            # backtrack(depth=depth + 1, current_number=int(oct(current_number)[2:]))

            # # [bksp]
            # backtrack(
            #     depth=depth + 1,
            #     current_number=0
            #     if current_number < 10
            #     else int(str(current_number)[:-1]),
            # )

            # [0->9]
            backtrack(
                depth=depth + 1,
                current_number=int(str(current_number).replace("0", "9")),
            )

            #  [5]
            backtrack(
                depth=depth + 1,
                current_number=5
                if current_number == 0
                else int(str(current_number) + "5"),
            )

            #  [1->9]
            backtrack(
                depth=depth + 1,
                current_number=int(str(current_number).replace("1", "9")),
            )

            # [oct]
            backtrack(depth=depth + 1, current_number=int(oct(current_number)[2:]))

            # [*7]
            backtrack(depth=depth + 1, current_number=current_number * 7)

            # [bksp]
            backtrack(
                depth=depth + 1,
                current_number=0
                if current_number < 10
                else int(str(current_number)[:-1]),
            )

            # [7]
            backtrack(
                depth=depth + 1,
                current_number=7
                if current_number == 0
                else int(str(current_number) + "7"),
            )

            # [*9]
            backtrack(depth=depth + 1, current_number=current_number * 9)

            # [/3]
            backtrack(depth=depth + 1, current_number=current_number // 3)

            return

        backtrack(depth=0, current_number=0)

        return sum(unique_numbers_reached)


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=False)
