"""
Solution for the day's puzzle
"""

import os
from typing import List
from unittest import result

import numpy as np

from utils.solver import Solver


class TodaySolver(Solver):
    """
    Contains input and solution for today
    """

    def solution(self, inp: List[str]):
        """Placeholder for the solution function"""

        instructions = []
        unique_locs = set()

        for line in inp:
            parsed_line = line.split(" ")

            if parsed_line[2] == "at":
                x, y = parsed_line[3].split(",")
                instructions.append(
                    {"type": "at", "loc": parsed_line[0], "x": int(x), "y": int(y)}
                )
                unique_locs.add(parsed_line[0])

            elif parsed_line[3] == "from":
                x, y = parsed_line[2].split(",")
                instructions.append(
                    {
                        "type": "shift",
                        "x_shift": int(x),
                        "y_shift": int(y),
                        "from": parsed_line[4],
                        "to": parsed_line[0],
                    }
                )
                unique_locs.add(parsed_line[0])
                unique_locs.add(parsed_line[4])
            else:
                instructions.append(
                    {
                        "type": "between",
                        "first_loc": parsed_line[3],
                        "center_loc": parsed_line[0],
                        "second_loc": parsed_line[5],
                    }
                )
                unique_locs.add(parsed_line[0])
                unique_locs.add(parsed_line[3])
                unique_locs.add(parsed_line[5])

        unique_locs = list(unique_locs)
        equations = []
        x_results = []
        y_results = []

        for i in instructions:
            if i["type"] == "at":
                equation = [0 for i in range(len(unique_locs))]
                equation[unique_locs.index(i["loc"])] = 1
                equations.append(equation)

                x_results.append(i["x"])
                y_results.append(i["y"])
            elif i["type"] == "shift":
                equation = [0 for i in range(len(unique_locs))]
                equation[unique_locs.index(i["to"])] = 1
                equation[unique_locs.index(i["from"])] = -1
                equations.append(equation)

                x_results.append(i["x_shift"])
                y_results.append(i["y_shift"])
            else:
                equation = [0 for i in range(len(unique_locs))]
                equation[unique_locs.index(i["first_loc"])] = 1
                equation[unique_locs.index(i["center_loc"])] = -2
                equation[unique_locs.index(i["second_loc"])] = 1
                equations.append(equation)

                x_results.append(0)
                y_results.append(0)

        x_results = np.linalg.lstsq(np.array(equations), np.array(x_results))
        y_results = np.linalg.lstsq(np.array(equations), np.array(y_results))

        print(x_results[0][unique_locs.index("X")])
        print(y_results[0][unique_locs.index("X")])

        return


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=True, solve_test_task=False)
