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

        known_locations = {}
        shift_from_instr = {}
        between_instr = {}

        for line in inp:
            parsed_line = line.split(" ")
            if parsed_line[2] == "at":
                x, y = parsed_line[3].split(",")
                known_locations[parsed_line[0]] = {"x": int(x), "y": int(y)}
            elif parsed_line[3] == "from":
                x, y = parsed_line[2].split(",")
                shift_from_instr[parsed_line[0]] = {
                    "x": int(x),
                    "y": int(y),
                    "from": parsed_line[4],
                }
            else:
                between_instr[parsed_line[0]] = (parsed_line[3], parsed_line[5])

        def location(loc: str) -> dict[str, int]:
            if loc in known_locations:
                return known_locations[loc]
            elif loc in shift_from_instr:
                from_loc = location(shift_from_instr[loc]["from"])
                x = from_loc["x"] + shift_from_instr[loc]["x"]
                y = from_loc["y"] + shift_from_instr[loc]["y"]
            else:
                first_loc = location(between_instr[loc][0])
                second_loc = location(between_instr[loc][1])
                x = (first_loc["x"] + second_loc["x"]) // 2
                y = (first_loc["y"] + second_loc["y"]) // 2

            known_locations[loc] = {"x": x, "y": y}

            return known_locations[loc]

        return location("SHOVEL")


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=True)
