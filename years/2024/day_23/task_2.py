"""
Solution for the day's puzzle
"""

import os
from typing import List
from utils.solver import Solver
import numpy as np


class TodaySolver(Solver):
    """
    Contains input and solution for today
    """

    def solution(self, inp: List[str]):
        """Placeholder for the solution function"""

        vertexes = set()
        edges = set()
        for line in inp:
            a, b = line.split("-")
            vertexes.add(a)
            vertexes.add(b)
            edges.add((a, b))

        vertex_edges = {}
        for v in vertexes:
            vertex_edges[v] = set()

        for a, b in edges:
            vertex_edges[a].add(b)
            vertex_edges[b].add(a)

        largest_interconnected_set = None
        length_of_largest_interconnected_set = 0

        for v in vertexes:
            interconnected_set = set([v])
            interconnected_set_neighbors = set(vertex_edges[v])
            while interconnected_set_neighbors:
                neighbors = list(interconnected_set_neighbors)
                size_of_potential_neighbors = []
                for w in neighbors:
                    size_of_potential_neighbors.append(
                        len(vertex_edges[w].intersection(neighbors))
                    )

                # sort neighbors by size of potential neighbors descending
                neighbors = [
                    x
                    for _, x in sorted(
                        zip(size_of_potential_neighbors, neighbors), reverse=True
                    )
                ]
                # add the neighbor with the biggest potential neighbors
                interconnected_set.add(neighbors[0])
                interconnected_set_neighbors = (
                    interconnected_set_neighbors.intersection(
                        vertex_edges[neighbors[0]]
                    )
                )

            if len(interconnected_set) > length_of_largest_interconnected_set:
                largest_interconnected_set = interconnected_set
                length_of_largest_interconnected_set = len(interconnected_set)

        largest_interconnected_list = list(largest_interconnected_set)
        largest_interconnected_list.sort()

        return ",".join(largest_interconnected_list)


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=True, solve_test_task=False)
