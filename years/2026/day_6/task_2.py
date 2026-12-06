"""
Solution for the day's puzzle
"""

import math
import os
import re

from utils.solver import Solver


class TodaySolver(Solver):
    """
    Contains input and solution for today
    """

    def solution(self, inp: list[str]):
        """Placeholder for the solution function"""

        adjacency_map = {}
        for line in inp:
            parsed_nodes = [int(i) for i in re.findall(r"\d+", line)]
            main_light = parsed_nodes[0]
            connected_lights = parsed_nodes[1:]

            if main_light not in adjacency_map:
                adjacency_map[main_light] = set()
            for l in connected_lights:
                adjacency_map[main_light].add(l)
                if l not in adjacency_map:
                    adjacency_map[l] = set()
                adjacency_map[l].add(main_light)

        # split lights into categories: corners, edges and center

        corners_adjacency_map = {}
        edges_adjacency_map = {}
        center_adjacency_map = {}

        for l, connected_lights in adjacency_map.items():
            if len(connected_lights) == 2:
                corners_adjacency_map[l] = connected_lights
            elif len(connected_lights) == 3:
                edges_adjacency_map[l] = connected_lights
            else:
                center_adjacency_map[l] = connected_lights

        # build the grid of lights
        L = int(math.sqrt(len(adjacency_map.keys())))

        # select corner and 1 adjacent light, search through all 8 options
        possible_corners = list(corners_adjacency_map.keys())
        for corner_l in possible_corners:
            connected_lights = list(corners_adjacency_map[corner_l])
            for connected_l in connected_lights:
                grid = [[0 for _ in range(L)] for _ in range(L)]

                grid[0][0] = corner_l
                grid[0][1] = connected_l
                used_l = set([corner_l, connected_l])

                # top edge
                for j in range(2, L):
                    prev_l = grid[0][j - 1]
                    current_l = next(
                        iter(
                            adjacency_map[prev_l] - used_l - center_adjacency_map.keys()
                        )
                    )
                    grid[0][j] = current_l
                    used_l.add(current_l)

                # fill in rest of the grid by looking at the row above
                for i in range(1, L):
                    for j in range(L):
                        current_l = next(iter(adjacency_map[grid[i - 1][j]] - used_l))
                        grid[i][j] = current_l
                        used_l.add(current_l)

                # check position of node 2026 if the placement of 1, 2 and 3 is correct∂
                # if grid[30][47] == 1 and grid[59][29] == 2 and grid[35][56] == 3:
                # if grid[20][11] == 1 and grid[22][10] == 2 and grid[20][12] == 3:

                results = {}
                for i in range(L):
                    for j in range(L):
                        if grid[i][j] == 2026:
                            results[2026] = {"x": i, "y": j}
                        elif grid[i][j] == 1:
                            results[1] = {"x": i, "y": j}
                        elif grid[i][j] == 2:
                            results[2] = {"x": i, "y": j}
                        elif grid[i][j] == 3:
                            results[3] = {"x": i, "y": j}

                x_delta = 47 - results[1]["x"]
                y_delta = 30 - results[1]["y"]

                for coords in results.values():
                    coords["x"] += x_delta
                    coords["y"] += y_delta

                print(results)


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=True, solve_test_task=False)
