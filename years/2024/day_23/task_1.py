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

        vertexes = set()
        edges = set()
        for line in inp:
            a, b = line.split("-")
            vertexes.add(a)
            vertexes.add(b)
            edges.add((a, b))

        # vertexes starting with a letter 't'
        t_vertexes = [v for v in vertexes if v.startswith("t")]

        vertex_edges = {}
        for v in vertexes:
            vertex_edges[v] = set()

        for a, b in edges:
            vertex_edges[a].add(b)
            vertex_edges[b].add(a)

        interconnected_triplets = set()
        for v in t_vertexes:
            for u in vertex_edges[v]:
                for w in vertex_edges[u]:
                    if w in vertex_edges[v]:
                        interconnected_triplets.add(tuple(sorted([v, u, w])))

        return len(interconnected_triplets)


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=True)
