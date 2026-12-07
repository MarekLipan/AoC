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

        known_locations = {}

        instr_queue = deque()

        import pdb

        for line in inp:
            parsed_line = line.split(" ")

            if parsed_line[2] == "at":
                x, y = parsed_line[3].split(",")
                known_locations[parsed_line[0]] = {"x": int(x), "y": int(y)}

            elif parsed_line[3] == "from":
                x, y = parsed_line[2].split(",")
                instr_queue.append(
                    {
                        "type": "shift",
                        "x_shift": int(x),
                        "y_shift": int(y),
                        "from": parsed_line[4],
                        "to": parsed_line[0],
                    }
                )
            else:
                instr_queue.append(
                    {
                        "type": "between",
                        "first_loc": parsed_line[3],
                        "center_loc": parsed_line[0],
                        "second_loc": parsed_line[5],
                    }
                )

        while "X" not in known_locations:
            print(f"Known locations: {len(known_locations)} Queue: {len(instr_queue)}")

            if len(known_locations) == 333:
                pdb.set_trace()

            instr = instr_queue.popleft()
            if instr["type"] == "shift":
                if (
                    instr["from"] in known_locations
                    and instr["to"] not in known_locations
                ):
                    known_locations[instr["to"]] = {
                        "x": known_locations[instr["from"]]["x"] + instr["x_shift"],
                        "y": known_locations[instr["from"]]["y"] + instr["y_shift"],
                    }
                elif (
                    instr["to"] in known_locations
                    and instr["from"] not in known_locations
                ):
                    known_locations[instr["from"]] = {
                        "x": known_locations[instr["to"]]["x"] - instr["x_shift"],
                        "y": known_locations[instr["to"]]["y"] - instr["y_shift"],
                    }
                elif (
                    instr["to"] not in known_locations
                    and instr["from"] not in known_locations
                ):
                    instr_queue.append(instr)
            else:
                if (
                    instr["first_loc"] in known_locations
                    and instr["second_loc"] in known_locations
                    and instr["center_loc"] not in known_locations
                ):
                    known_locations[instr["center_loc"]] = {
                        "x": (
                            known_locations[instr["first_loc"]]["x"]
                            + known_locations[instr["second_loc"]]["x"]
                        )
                        // 2,
                        "y": (
                            known_locations[instr["first_loc"]]["y"]
                            + known_locations[instr["second_loc"]]["y"]
                        )
                        // 2,
                    }
                elif (
                    instr["first_loc"] not in known_locations
                    and instr["second_loc"] in known_locations
                    and instr["center_loc"] in known_locations
                ):
                    known_locations[instr["first_loc"]] = {
                        "x": int(
                            2 * known_locations[instr["center_loc"]]["x"]
                            - known_locations[instr["second_loc"]]["x"]
                        ),
                        "y": int(
                            2 * known_locations[instr["center_loc"]]["y"]
                            - known_locations[instr["second_loc"]]["y"]
                        ),
                    }
                elif (
                    instr["first_loc"] in known_locations
                    and instr["second_loc"] not in known_locations
                    and instr["center_loc"] in known_locations
                ):
                    known_locations[instr["second_loc"]] = {
                        "x": int(
                            2 * known_locations[instr["center_loc"]]["x"]
                            - known_locations[instr["first_loc"]]["x"]
                        ),
                        "y": int(
                            2 * known_locations[instr["center_loc"]]["y"]
                            - known_locations[instr["first_loc"]]["y"]
                        ),
                    }
                elif (
                    instr["first_loc"] in known_locations
                    and instr["second_loc"] in known_locations
                    and instr["center_loc"] in known_locations
                ):
                    continue
                else:
                    instr_queue.append(instr)

        return known_locations["X"]


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=True, solve_test_task=False)
