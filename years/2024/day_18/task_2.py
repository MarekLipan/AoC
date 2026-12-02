"""
Solution for the day's puzzle
"""

import os
from typing import List
from utils.solver import Solver
import re
from tqdm import tqdm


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
        H: int = 71,
        W: int = 71,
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
        if position[0] > 0 and field[position[0] - 1][position[1]] != "#":
            next_positions.append((position[0] - 1, position[1]))
        if position[0] + 1 < H and field[position[0] + 1][position[1]] != "#":
            next_positions.append((position[0] + 1, position[1]))
        if position[1] > 0 and field[position[0]][position[1] - 1] != "#":
            next_positions.append((position[0], position[1] - 1))
        if position[1] + 1 < W and field[position[0]][position[1] + 1] != "#":
            next_positions.append((position[0], position[1] + 1))

        for next_position in next_positions:

            if TodaySolver.step_in_maze(
                field, field_steps, path_len + 1, next_position, end
            ):
                return True

        return False

    def solution(self, inp: List[str]):
        """Placeholder for the solution function"""

        W, H = 71, 71

        # create empty field
        field = [["." for _ in range(W)] for _ in range(H)]
        start = (0, 0)

        checkpoint = 1000
        for i in inp[:checkpoint]:
            x, y = re.findall("(\d+)", i)
            field[int(y)][int(x)] = "#"

        for i in tqdm(inp[checkpoint:]):
            x, y = re.findall("(\d+)", i)
            field[int(y)][int(x)] = "#"
            end = (70, 70)
            field_steps = [[900 for _ in range(W)] for _ in range(H)]

            TodaySolver.step_in_maze(field, field_steps, 0, start, end)
            if field_steps[end[0]][end[1]] == 900:
                return f"{x},{y}"

        return None


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=True, solve_test_task=False)
