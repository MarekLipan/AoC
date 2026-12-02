"""
Solution for the day's puzzle
"""

import os
from typing import List
from utils.solver import Solver
from copy import deepcopy


class TodaySolver(Solver):
    """
    Contains input and solution for today
    """

    def solution(self, inp: List[str]):
        """Placeholder for the solution function"""

        variables = {}
        operations = set()
        for i, line in enumerate(inp):
            if line == "":
                gap = i
                break
            variable, value = line.split(": ")
            variables[variable] = bool(int(value))

        for i in range(gap + 1, len(inp)):
            line = inp[i]
            a, o, b, _, r = line.split(" ")
            operations.add((a, o, b, r))

        while operations:
            operations_copy = deepcopy(operations)
            for a, o, b, r in operations_copy:
                if a in variables:
                    a_value = variables[a]
                else:
                    continue
                if b in variables:
                    b_value = variables[b]
                else:
                    continue

                if o == "AND":
                    variables[r] = a_value & b_value
                elif o == "OR":
                    variables[r] = a_value | b_value
                else:
                    # XOR
                    variables[r] = a_value ^ b_value

                operations.remove((a, o, b, r))

        z_values = {}
        for v, value in variables.items():
            if v.startswith("z"):
                z_values[int(v.replace("z", ""))] = value

        result = ""
        for i in range(len(z_values)):
            result += str(int(z_values[i]))

        result = result[::-1]

        # turn binary to decimal
        result = int(result, 2)

        return result


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=True)
