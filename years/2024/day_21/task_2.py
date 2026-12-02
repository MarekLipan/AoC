"""
Solution for the day's puzzle
"""

import os
from typing import List
from utils.solver import Solver
import itertools
from tqdm import tqdm


class TodaySolver(Solver):
    """
    Contains input and solution for today
    """

    @staticmethod
    def get_length_after_25_cycles(
        path_string: str,
        cycle: int,
        memory: dict,
        shortest_paths_directions: dict,
        direction_pad: List[List[str]],
        direction_pad_positions: dict,
    ):
        if cycle == 25:
            return len(path_string)

        # split after A
        a_splits = []
        i = 0
        for j in range(len(path_string)):
            if path_string[j] == "A":
                a_splits.append(path_string[i : j + 1])
                i = j + 1

        L = 0
        for a in a_splits:
            if (a, cycle) in memory:
                L += memory[(a, cycle)]
            else:
                possible_paths = TodaySolver.find_direction_pad_paths(
                    [[s for s in a]],
                    shortest_paths_directions,
                    direction_pad,
                    direction_pad_positions,
                )
                a_L = TodaySolver.get_length_after_25_cycles(
                    "".join(possible_paths[0]),
                    cycle + 1,
                    memory,
                    shortest_paths_directions,
                    direction_pad,
                    direction_pad_positions,
                )
                memory[(a, cycle)] = a_L
                L += a_L

        return L

    @staticmethod
    def find_direction_pad_paths(
        input_paths: List[str],
        shortest_paths_directions: dict,
        direction_pad: List[List[str]],
        direction_pad_positions: dict,
    ):
        output_paths = []
        position = direction_pad_positions["A"]
        for p in input_paths:
            path_candidates = []
            for i in p:
                paths = shortest_paths_directions.get(
                    (direction_pad[position[0]][position[1]], i)
                )
                paths = [p + ["A"] for p in paths]
                path_candidates.append(paths)
                position = direction_pad_positions[i]

            # possible combinations of paths for robot
            output_paths.extend(
                [list(itertools.chain(*p)) for p in itertools.product(*path_candidates)]
            )

        # # keep only output paths with lowest length
        # keep_paths = []
        # min_length = float("inf")
        # for p in output_paths:
        #     min_length = min(len(p), min_length)
        # for p in output_paths:
        #     if len(p) == min_length:
        #         keep_paths.append(p)
        return output_paths

    def solution(self, inp: List[str]):
        """Placeholder for the solution function"""

        result = 0

        num_pad = [["7", "8", "9"], ["4", "5", "6"], ["1", "2", "3"], [" ", "0", "A"]]
        num_pad_positions = {}
        all_nums = [str(i) for i in range(10)] + ["A"]
        direction_pad = [[" ", "^", "A"], ["<", "v", ">"]]
        direction_pad_positions = {}
        all_directions = ["^", "v", "<", ">", "A"]

        for i, row in enumerate(num_pad):
            for j, num in enumerate(row):
                num_pad_positions[num] = (i, j)
        for i, row in enumerate(direction_pad):
            for j, direction in enumerate(row):
                direction_pad_positions[direction] = (i, j)

        shortest_paths_nums = {}
        for i in all_nums:
            for j in all_nums:
                shortest_paths_nums[(i, j)] = []

        shortest_paths_directions = {}
        for i in all_directions:
            for j in all_directions:
                shortest_paths_directions[(i, j)] = []

        # find shortest paths on num pad
        for start, end in shortest_paths_nums.keys():
            start_y, start_x = num_pad_positions[start]
            end_y, end_x = num_pad_positions[end]
            y_diff = end_y - start_y
            x_diff = end_x - start_x

            if x_diff > 0:
                vertical = [">"] * x_diff
            elif x_diff < 0:
                vertical = ["<"] * abs(x_diff)
            else:
                vertical = []

            if y_diff > 0:
                horizontal = ["v"] * y_diff
            elif y_diff < 0:
                horizontal = ["^"] * abs(y_diff)
            else:
                horizontal = []

            if len(vertical) == 0 and len(horizontal) == 0:
                shortest_paths_nums[(start, end)] = [[]]
            elif len(vertical) == 0:
                shortest_paths_nums[(start, end)] = [horizontal]
            elif len(horizontal) == 0:
                shortest_paths_nums[(start, end)] = [vertical]
            else:
                shortest_paths_nums[(start, end)] = [
                    vertical + horizontal,
                    horizontal + vertical,
                ]

        # delete those paths that go through the gap
        for (start, end), paths in shortest_paths_nums.items():
            keep_paths = []
            for p in paths:
                keep = True
                position = num_pad_positions[start]
                for direction in p:
                    if direction == ">":
                        position = position[0], position[1] + 1
                    elif direction == "<":
                        position = position[0], position[1] - 1
                    elif direction == "v":
                        position = position[0] + 1, position[1]
                    elif direction == "^":
                        position = position[0] - 1, position[1]
                    if num_pad_positions[" "] == position:
                        keep = False
                        break
                if keep:
                    keep_paths.append(p)
            shortest_paths_nums[(start, end)] = keep_paths

        shortest_paths_directions = {
            ("^", "^"): [[]],
            ("^", "v"): [["v"]],
            ("^", "<"): [["v", "<"]],
            # ("^", ">"): [[">", "v"], ["v", ">"]],
            ("^", ">"): [["v", ">"]],
            ###
            ("^", "A"): [[">"]],
            ("v", "^"): [["^"]],
            ("v", "v"): [[]],
            ("v", "<"): [["<"]],
            ("v", ">"): [[">"]],
            # ("v", "A"): [[">", "^"], ["^", ">"]],
            ("v", "A"): [["^", ">"]],
            ###
            ("<", "^"): [[">", "^"]],
            ("<", "v"): [[">"]],
            ("<", "<"): [[]],
            ("<", ">"): [[">", ">"]],
            ("<", "A"): [[">", ">", "^"]],
            # (">", "^"): [["<", "^"], ["^", "<"]],
            (">", "^"): [["<", "^"]],
            ###
            (">", "v"): [["<"]],
            (">", "<"): [["<", "<"]],
            (">", ">"): [[]],
            (">", "A"): [["^"]],
            ("A", "^"): [["<"]],
            # ("A", "v"): [["<", "v"], ["v", "<"]],
            ("A", "v"): [["<", "v"]],
            ###
            ("A", "<"): [["v", "<", "<"]],
            ("A", ">"): [["v"]],
            ("A", "A"): [[]],
        }

        for i in inp:
            instructions = [j for j in i]
            # (instructions)
            possible_paths_0 = []

            position_0 = num_pad_positions["A"]

            for i0 in instructions:
                paths = shortest_paths_nums.get(
                    (num_pad[position_0[0]][position_0[1]], i0)
                )
                paths = [p + ["A"] for p in paths]
                possible_paths_0.append(paths)
                position_0 = num_pad_positions[i0]
            # possible combinations of paths for robot 0
            possible_paths_0 = [
                list(itertools.chain(*p)) for p in itertools.product(*possible_paths_0)
            ]

            possible_paths = possible_paths_0

            path_lengths = []
            for p in possible_paths:
                path_lengths.append(
                    TodaySolver.get_length_after_25_cycles(
                        "".join(p),
                        0,
                        {},
                        shortest_paths_directions,
                        direction_pad,
                        direction_pad_positions,
                    )
                )

            # extract number from instructions
            instr_number = int("".join(instructions[:-1]))

            result += instr_number * min(path_lengths)

        return result


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=True, solve_test_task=False)
