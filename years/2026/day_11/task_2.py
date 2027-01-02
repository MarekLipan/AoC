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

        expressions = []
        for line in inp:
            expressions.append(line.split()[2:])

        current_possible_accs = {2026}
        curr_min = 2026
        curr_max = 2026

        import pdb

        expr_no = 1
        while expressions:
            # pdb.set_trace()
            # print(
            #     f"True set min: {min(current_possible_accs)} max: {max(current_possible_accs)}"
            # )
            # print(f"Current set: {current_possible_accs}")
            e = expressions.pop()
            print(f"expr_no: {expr_no}")
            print(f"{e}")

            expr_no += 1

            if e[0] == "acc":
                M = int(e[2])
            else:
                M = int(e[0])

            next_possible_accs = set()
            if len(e) == 3 and e[1] == "+":
                while current_possible_accs:
                    acc = current_possible_accs.pop()
                    next_possible_accs.add(acc - M)
            elif len(e) == 3 and e[1] == "-":
                while current_possible_accs:
                    acc = current_possible_accs.pop()
                    next_possible_accs.add(M - acc)
            elif len(e) == 7:
                T = int(e[6])
                if e[1] == "+" and e[5] == ">":
                    while current_possible_accs:
                        acc = current_possible_accs.pop()
                        next_acc = acc - M
                        if next_acc > T:
                            next_possible_accs.add(next_acc)
                        if acc <= T:
                            next_possible_accs.add(acc)
                elif e[1] == "+" and e[5] == "<":
                    while current_possible_accs:
                        acc = current_possible_accs.pop()
                        next_acc = acc - M
                        if next_acc < T:
                            next_possible_accs.add(next_acc)
                        if acc >= T:
                            next_possible_accs.add(acc)
                elif e[1] == "-" and e[5] == ">":
                    while current_possible_accs:
                        acc = current_possible_accs.pop()
                        next_acc = M - acc
                        if next_acc > T:
                            next_possible_accs.add(next_acc)
                        if acc <= T:
                            next_possible_accs.add(acc)
                elif e[1] == "-" and e[5] == "<":
                    while current_possible_accs:
                        acc = current_possible_accs.pop()
                        next_acc = M - acc
                        if next_acc < T:
                            next_possible_accs.add(next_acc)
                        if acc >= T:
                            next_possible_accs.add(acc)

            if len(e) == 3 and e[1] == "+":
                prev_min = curr_min - M
                prev_max = curr_max - M
            elif len(e) == 3 and e[1] == "-":
                prev_max = M - curr_min
                prev_min = M - curr_max
            elif len(e) == 7:
                T = int(e[6])
                if e[1] == "+" and e[5] == ">":
                    # min
                    if curr_min <= T:
                        prev_min = curr_min
                    elif curr_min - M > T:
                        prev_min = curr_min - M
                    else:
                        prev_min = T + 1
                    # max
                    if curr_max - M > T:
                        prev_max = curr_max - M
                    elif curr_max > T:
                        prev_max = T
                    else:
                        prev_max = curr_max

                elif e[1] == "-" and e[5] == ">":
                    # min
                    if curr_min <= T:
                        prev_min = curr_min
                    elif M - curr_min > T:
                        prev_min = M - curr_min
                    else:
                        prev_min = T + 1
                    # max
                    if M - curr_min > T:
                        prev_max = M - curr_min
                    elif curr_min > T:
                        prev_max = T
                    else:
                        prev_max = curr_min

                elif e[1] == "+" and e[5] == "<":
                    # max
                    if curr_max >= T:
                        prev_max = curr_max
                    elif curr_max - M < T:
                        prev_max = curr_max - M
                    else:
                        prev_max = T + 1
                    # min
                    if curr_min - M < T:
                        prev_min = curr_min - M
                    elif curr_min < T:
                        prev_min = T
                    else:
                        prev_min = curr_min

                elif e[1] == "-" and e[5] == "<":
                    # max
                    if curr_max >= T:
                        prev_max = curr_max
                    elif M - curr_max < T:
                        prev_max = M - curr_max
                    else:
                        prev_max = T + 1
                    # min
                    if M - curr_max < T:
                        prev_min = M - curr_max
                    elif curr_max < T:
                        prev_min = T
                    else:
                        prev_min = curr_max

            # current_possible_accs = next_possible_accs
            curr_max = prev_max
            curr_min = prev_min

            # print(f"True Result: {len(current_possible_accs)}")
            print(f"App. Result: {curr_max - curr_min + 1}")
            print(f"Cur. set min: {curr_min} max: {curr_max}")

        return None


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=True, solve_test_task=False)
