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

        unique_numbers_reached = set()
        queue = deque([0])

        while queue:
            current_number = queue.popleft()

            # # [9]
            # next_number = 9 if current_number == 0 else int(str(current_number) + "9")
            # if next_number < 10000 and next_number not in unique_numbers_reached:
            #     unique_numbers_reached.add(next_number)
            #     queue.append(next_number)

            # # [*9]
            # next_number = current_number * 9
            # if next_number < 10000 and next_number not in unique_numbers_reached:
            #     unique_numbers_reached.add(next_number)
            #     queue.append(next_number)

            # # [/2]
            # next_number = current_number // 2
            # if next_number < 10000 and next_number not in unique_numbers_reached:
            #     unique_numbers_reached.add(next_number)
            #     queue.append(next_number)

            # # [1->9]
            # next_number = int(str(current_number).replace("1", "9"))
            # if next_number < 10000 and next_number not in unique_numbers_reached:
            #     unique_numbers_reached.add(next_number)
            #     queue.append(next_number)

            # # [oct]
            # next_number = int(oct(current_number)[2:])
            # if next_number < 10000 and next_number not in unique_numbers_reached:
            #     unique_numbers_reached.add(next_number)
            #     queue.append(next_number)

            # # [bksp]
            # next_number = 0 if current_number < 10 else int(str(current_number)[:-1])
            # if next_number < 10000 and next_number not in unique_numbers_reached:
            #     unique_numbers_reached.add(next_number)
            #     queue.append(next_number)

            # [0->9]
            next_number = int(str(current_number).replace("0", "9"))
            if next_number < 10000 and next_number not in unique_numbers_reached:
                unique_numbers_reached.add(next_number)
                queue.append(next_number)

            #  [5]
            next_number = 5 if current_number == 0 else int(str(current_number) + "5")
            if next_number < 10000 and next_number not in unique_numbers_reached:
                unique_numbers_reached.add(next_number)
                queue.append(next_number)

            #  [1->9]
            next_number = int(str(current_number).replace("1", "9"))
            if next_number < 10000 and next_number not in unique_numbers_reached:
                unique_numbers_reached.add(next_number)
                queue.append(next_number)

            # [oct]
            next_number = int(oct(current_number)[2:])
            if next_number < 10000 and next_number not in unique_numbers_reached:
                unique_numbers_reached.add(next_number)
                queue.append(next_number)

            # [*7]
            next_number = current_number * 7
            if next_number < 10000 and next_number not in unique_numbers_reached:
                unique_numbers_reached.add(next_number)
                queue.append(next_number)

            # [bksp]
            next_number = 0 if current_number < 10 else int(str(current_number)[:-1])
            if next_number < 10000 and next_number not in unique_numbers_reached:
                unique_numbers_reached.add(next_number)
                queue.append(next_number)

            # [7]
            next_number = 7 if current_number == 0 else int(str(current_number) + "7")
            if next_number < 10000 and next_number not in unique_numbers_reached:
                unique_numbers_reached.add(next_number)
                queue.append(next_number)

            # [*9]
            next_number = current_number * 9
            if next_number < 10000 and next_number not in unique_numbers_reached:
                unique_numbers_reached.add(next_number)
                queue.append(next_number)

            # [/3]
            next_number = current_number // 3
            if next_number < 10000 and next_number not in unique_numbers_reached:
                unique_numbers_reached.add(next_number)
                queue.append(next_number)

        return sum(unique_numbers_reached)


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=False)
