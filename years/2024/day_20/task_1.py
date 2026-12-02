"""
Solution for the day's puzzle
"""

import os
from typing import List
from utils.solver import Solver
import sys

sys.setrecursionlimit(10000000)


class TodaySolver(Solver):
    """
    Contains input and solution for today
    """

    @staticmethod
    def step_in_maze(
        field: List[List[str]],
        field_steps: List[List[int]],
        path_len: int,
        position: tuple,
        end: tuple,
    ):
        """Recursive function to step in the maze and find shortest path"""
        # note down how many steps it took to reach this position and stop path if it is longer than the shortest path
        if field_steps[position[0]][position[1]] > path_len:
            field_steps[position[0]][position[1]] = path_len
        else:
            return
        # stop if the end is reached
        if position == end:
            return

        # find possible next directions
        next_positions = []
        if field[position[0] - 1][position[1]] != "#":
            next_positions.append((position[0] - 1, position[1]))
        if field[position[0] + 1][position[1]] != "#":
            next_positions.append((position[0] + 1, position[1]))
        if field[position[0]][position[1] - 1] != "#":
            next_positions.append((position[0], position[1] - 1))
        if field[position[0]][position[1] + 1] != "#":
            next_positions.append((position[0], position[1] + 1))

        for next_position in next_positions:

            if TodaySolver.step_in_maze(
                field, field_steps, path_len + 1, next_position, end
            ):
                return True

        return False

    def solution(self, inp: List[str]):
        """Placeholder for the solution function"""

        for i, row in enumerate(inp):
            if "S" in row:
                start = (i, row.index("S"))
            if "E" in row:
                end = (i, row.index("E"))

        print(start, end)

        recursion_limit = 10000000

        field = [list(row) for row in inp]
        field_steps_S_E = [
            [recursion_limit for _ in range(len(field[0]))] for _ in range(len(field))
        ]
        field_steps_E_S = [
            [recursion_limit for _ in range(len(field[0]))] for _ in range(len(field))
        ]

        TodaySolver.step_in_maze(field, field_steps_S_E, 0, start, end)
        TodaySolver.step_in_maze(field, field_steps_E_S, 0, end, start)

        base_race_time = field_steps_S_E[end[0]][end[1]]
        print(base_race_time)

        cheats_time = {}

        for i, row in enumerate(field):
            for j, _ in enumerate(row):
                if field[i][j] != "#":
                    continue
                # if on the edge continue
                if i == 0 or i == len(field) - 1 or j == 0 or j == len(row) - 1:
                    continue
                # check if it connects path from S to E and E to S
                S_E = min(
                    [
                        field_steps_S_E[i - 1][j],
                        field_steps_S_E[i + 1][j],
                        field_steps_S_E[i][j - 1],
                        field_steps_S_E[i][j + 1],
                    ]
                )
                E_S = min(
                    [
                        field_steps_E_S[i - 1][j],
                        field_steps_E_S[i + 1][j],
                        field_steps_E_S[i][j - 1],
                        field_steps_E_S[i][j + 1],
                    ]
                )
                if S_E < recursion_limit and E_S < recursion_limit:
                    cheats_time[(i, j)] = S_E + E_S + 2

        result = 0
        for k, v in cheats_time.items():
            if v <= base_race_time - 100:
                result += 1

        with open(
            "/Users/marek.lipan/Desktop/Projects/AoC/years/2024/day_20/task_1_debug.txt",
            "w",
            encoding="utf-8",
        ) as f:
            for i in range(len(field)):
                for j in range(len(field[i])):
                    if field[i][j] == "#":
                        f.write("#")
                    elif field[i][j] == "S":
                        f.write("S")
                    elif field[i][j] == "E":
                        f.write("E")
                    elif field_steps_S_E[i][j] < recursion_limit:
                        f.write("o")
                    elif field_steps_E_S[i][j] < recursion_limit:
                        f.write("x")
                    else:
                        f.write(".")
                f.write("\n")

        return result


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=True, solve_test_task=False)
