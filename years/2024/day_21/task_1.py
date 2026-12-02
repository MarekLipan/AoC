"""
Solution for the day's puzzle
"""

import os
from typing import List
from utils.solver import Solver
from copy import deepcopy
import itertools


class TodaySolver(Solver):
    """
    Contains input and solution for today
    """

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

        # find shortest paths on direction pad
        for start, end in shortest_paths_directions.keys():
            start_y, start_x = direction_pad_positions[start]
            end_y, end_x = direction_pad_positions[end]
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
                shortest_paths_directions[(start, end)] = [[]]
            elif len(vertical) == 0:
                shortest_paths_directions[(start, end)] = [horizontal]
            elif len(horizontal) == 0:
                shortest_paths_directions[(start, end)] = [vertical]
            else:
                shortest_paths_directions[(start, end)] = [
                    vertical + horizontal,
                    horizontal + vertical,
                ]

        # delete those paths that go through the gap
        for (start, end), paths in shortest_paths_directions.items():
            keep_paths = []
            for p in paths:
                keep = True
                position = direction_pad_positions[start]
                for direction in p:
                    if direction == ">":
                        position = position[0], position[1] + 1
                    elif direction == "<":
                        position = position[0], position[1] - 1
                    elif direction == "v":
                        position = position[0] + 1, position[1]
                    elif direction == "^":
                        position = position[0] - 1, position[1]
                    if direction_pad_positions[" "] == position:
                        keep = False
                        break
                if keep:
                    keep_paths.append(p)
            shortest_paths_directions[(start, end)] = keep_paths

        for i in inp:
            instructions = [j for j in i]
            print(instructions)
            possible_paths_0 = []
            possible_paths_1 = []
            possible_paths_2 = []

            position_0 = num_pad_positions["A"]
            position_1 = direction_pad_positions["A"]
            position_2 = direction_pad_positions["A"]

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

            for p0 in possible_paths_0:
                path_candidates = []
                for i1 in p0:
                    paths = shortest_paths_directions.get(
                        (direction_pad[position_1[0]][position_1[1]], i1)
                    )
                    paths = [p + ["A"] for p in paths]
                    path_candidates.append(paths)
                    position_1 = direction_pad_positions[i1]

                # possible combinations of paths for robot 1
                possible_paths_1.extend(
                    [
                        list(itertools.chain(*p))
                        for p in itertools.product(*path_candidates)
                    ]
                )

            for p1 in possible_paths_1:
                path_candidates = []
                for i2 in p1:
                    paths = shortest_paths_directions.get(
                        (direction_pad[position_2[0]][position_2[1]], i2)
                    )
                    paths = [p + ["A"] for p in paths]
                    path_candidates.append(paths)
                    position_2 = direction_pad_positions[i2]

                # possible combinations of paths for robot 2
                possible_paths_2.extend(
                    [
                        list(itertools.chain(*p))
                        for p in itertools.product(*path_candidates)
                    ]
                )

            # find length of the shortest path
            min_length = 1000000
            for p2 in possible_paths_2:
                if len(p2) < min_length:
                    min_length = len(p2)

            # extract number from instructions
            instr_number = int("".join(instructions[:-1]))

            result += instr_number * min_length

            # # ALTERNATIVE
            # # steps of robot 0 (on num pad)
            # for i0 in instructions:

            #     # possible paths for robot 0 (on num pad)
            #     p0s = deepcopy(
            #         shortest_paths_nums.get((num_pad[position_0[0]][position_0[1]], i0))
            #     )

            #     position_0 = num_pad_positions[i0]

            #     # iterate over possible paths for robot 0
            #     for p0 in p0s:
            #         p0.append("A")

            #         print("p0", p0)

            #         # steps of robot 1 (on direction pad) on a given path
            #         for i1 in p0:

            #             # possible paths for robot 1 (on direction pad)
            #             p1s = deepcopy(
            #                 shortest_paths_directions.get(
            #                     (direction_pad[position_1[0]][position_1[1]], i1)
            #                 )
            #             )
            #             position_1 = direction_pad_positions[i1]

            #             # iterate over possible paths for robot 1
            #             for p1 in p1s:
            #                 p1.append("A")

            #                 print("p1", p1)

            #                 # steps of robot 2 (on direction pad) on a given path
            #                 for i2 in p1:
            #                     # possible paths for robot 2 (on direction pad)
            #                     p2s = deepcopy(
            #                         shortest_paths_directions.get(
            #                             (
            #                                 direction_pad[position_2[0]][position_2[1]],
            #                                 i2,
            #                             )
            #                         )
            #                     )
            #                     position_2 = direction_pad_positions[i2]

            #                     # iterate over possible paths for robot 2
            #                     for p2 in p2s:
            #                         p2.append("A")

            #                         print("p2", p2)
            #                         break
            #                     break

            #             break

            #         break

            #     break

            # break

        return result


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=True)
