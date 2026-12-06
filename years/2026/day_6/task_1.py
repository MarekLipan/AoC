"""
Solution for the day's puzzle
"""

import math
import os
import re
from typing import List

from utils.solver import Solver


class TodaySolver(Solver):
    """
    Contains input and solution for today
    """

    def solution(self, inp: List[str]):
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

        grid = [[0 for _ in range(L)] for _ in range(L)]

        # place one randomly selected corner in top left
        l = next(iter(corners_adjacency_map.keys()))
        connected_lights = list(corners_adjacency_map[l])
        grid[0][0] = l

        used_l = set([l])

        # top edge
        for j in range(1, L):
            prev_l = grid[0][j - 1]
            current_l = next(
                iter(adjacency_map[prev_l] - used_l - center_adjacency_map.keys())
            )
            grid[0][j] = current_l
            used_l.add(current_l)

        # fill in rest of the grid by looking at the row above
        for i in range(1, L):
            for j in range(L):
                current_l = next(iter(adjacency_map[grid[i - 1][j]] - used_l))
                grid[i][j] = current_l
                used_l.add(current_l)

        central_l = grid[L // 2][L // 2]

        return central_l


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=True)
