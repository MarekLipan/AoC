"""
Solution for the day's puzzle
"""

import os
from collections import deque
from dataclasses import dataclass
from typing import List

from utils.solver import Solver


class TodaySolver(Solver):
    """
    Contains input and solution for today
    """

    def solution(self, inp: List[str]):
        """Placeholder for the solution function"""

        @dataclass
        class State:
            queue: deque
            field: list[list[str]]
            comp_field: list[list[int]]
            comp_map: dict[int, set[tuple[int, int]]]
            possible: dict[tuple[int, int], set[str]]

            def copy(self) -> "State":
                return State(
                    deque(self.queue),
                    [row[:] for row in self.field],
                    [row[:] for row in self.comp_field],
                    {c: set(p) for c, p in self.comp_map.items()},
                    {k: set(v) for k, v in self.possible.items()},
                )

        M = len(inp)
        N = len(inp[0])

        # transform to array
        inp = [list(line) for line in inp]

        # establish unconnected components
        component_to_positions_map = {}
        components_field = []
        for _ in range(M):
            new_line = []
            for _ in range(N):
                new_line.append(0)
            components_field.append(new_line)

        new_component_index = 1
        circuit_tile_types = {"|", "-", "F", "7", "L", "J"}

        for m in range(M):
            for n in range(N):
                if inp[m][n] in circuit_tile_types and components_field[m][n] == 0:
                    component_to_positions_map[new_component_index] = set()
                    # spread the component index within the component
                    component_queue = deque([(m, n)])
                    while component_queue:
                        i, j = component_queue.popleft()
                        components_field[i][j] = new_component_index
                        component_to_positions_map[new_component_index].add((i, j))
                        if inp[i][j] == "|":
                            if (
                                inp[i - 1][j] in circuit_tile_types
                                and components_field[i - 1][j] == 0
                            ):
                                component_queue.append((i - 1, j))
                            if (
                                inp[i + 1][j] in circuit_tile_types
                                and components_field[i + 1][j] == 0
                            ):
                                component_queue.append((i + 1, j))
                        elif inp[i][j] == "-":
                            if (
                                inp[i][j - 1] in circuit_tile_types
                                and components_field[i][j - 1] == 0
                            ):
                                component_queue.append((i, j - 1))
                            if (
                                inp[i][j + 1] in circuit_tile_types
                                and components_field[i][j + 1] == 0
                            ):
                                component_queue.append((i, j + 1))
                        elif inp[i][j] == "F":
                            if (
                                inp[i][j + 1] in circuit_tile_types
                                and components_field[i][j + 1] == 0
                            ):
                                component_queue.append((i, j + 1))
                            if (
                                inp[i + 1][j] in circuit_tile_types
                                and components_field[i + 1][j] == 0
                            ):
                                component_queue.append((i + 1, j))
                        elif inp[i][j] == "7":
                            if (
                                inp[i][j - 1] in circuit_tile_types
                                and components_field[i][j - 1] == 0
                            ):
                                component_queue.append((i, j - 1))
                            if (
                                inp[i + 1][j] in circuit_tile_types
                                and components_field[i + 1][j] == 0
                            ):
                                component_queue.append((i + 1, j))
                        elif inp[i][j] == "L":
                            if (
                                inp[i][j + 1] in circuit_tile_types
                                and components_field[i][j + 1] == 0
                            ):
                                component_queue.append((i, j + 1))
                            if (
                                inp[i - 1][j] in circuit_tile_types
                                and components_field[i - 1][j] == 0
                            ):
                                component_queue.append((i - 1, j))
                        elif inp[i][j] == "J":
                            if (
                                inp[i][j - 1] in circuit_tile_types
                                and components_field[i][j - 1] == 0
                            ):
                                component_queue.append((i, j - 1))
                            if (
                                inp[i - 1][j] in circuit_tile_types
                                and components_field[i - 1][j] == 0
                            ):
                                component_queue.append((i - 1, j))

                    new_component_index += 1

        def find_possible_tiles(s: State, m: int, n: int) -> tuple[str]:
            # for undetermined tile find the current standing options
            possible_tiles = {"|", "-", "F", "7", "L", "J"}
            connects_left = n > 0 and s.field[m][n - 1] in {"-", "F", "L"}
            connects_right = n < N - 1 and s.field[m][n + 1] in {"-", "7", "J"}
            connects_down = m < M - 1 and s.field[m + 1][n] in {"|", "L", "J"}
            connects_top = m > 0 and s.field[m - 1][n] in {"|", "F", "7"}

            does_not_connect_left = n == 0 or s.field[m][n - 1] in {
                "#",
                "7",
                "J",
                "|",
            }
            does_not_connect_right = n == N - 1 or s.field[m][n + 1] in {
                "#",
                "F",
                "L",
                "|",
            }
            does_not_connect_down = m == M - 1 or s.field[m + 1][n] in {
                "#",
                "F",
                "7",
                "-",
            }
            does_not_connect_top = m == 0 or s.field[m - 1][n] in {
                "#",
                "L",
                "J",
                "-",
            }

            if connects_left:
                possible_tiles -= {"|", "F", "L"}
            if connects_right:
                possible_tiles -= {"|", "7", "J"}
            if connects_down:
                possible_tiles -= {"-", "L", "J"}
            if connects_top:
                possible_tiles -= {"-", "F", "7"}
            if does_not_connect_left:
                possible_tiles -= {"-", "7", "J"}
            if does_not_connect_right:
                possible_tiles -= {"-", "F", "L"}
            if does_not_connect_down:
                possible_tiles -= {"|", "F", "7"}
            if does_not_connect_top:
                possible_tiles -= {"|", "L", "J"}

            # if it would create a new connection to a component with the same component id, delete unless this is the very last unresolved tile
            if len(s.comp_map) > 1:
                if (
                    n > 0
                    and m > 0
                    and s.comp_field[m][n - 1] > 0
                    and s.comp_field[m - 1][n] > 0
                    and s.comp_field[m][n - 1] == s.comp_field[m - 1][n]
                ):
                    possible_tiles.discard("J")
                if (
                    n > 0
                    and n < N - 1
                    and s.comp_field[m][n - 1] > 0
                    and s.comp_field[m][n + 1] > 0
                    and s.comp_field[m][n - 1] == s.comp_field[m][n + 1]
                ):
                    possible_tiles.discard("-")
                if (
                    n > 0
                    and m < M - 1
                    and s.comp_field[m][n - 1] > 0
                    and s.comp_field[m + 1][n] > 0
                    and s.comp_field[m][n - 1] == s.comp_field[m + 1][n]
                ):
                    possible_tiles.discard("7")
                if (
                    m > 0
                    and n < N - 1
                    and s.comp_field[m][n + 1] > 0
                    and s.comp_field[m - 1][n] > 0
                    and s.comp_field[m - 1][n] == s.comp_field[m][n + 1]
                ):
                    possible_tiles.discard("L")
                if (
                    m > 0
                    and m < M - 1
                    and s.comp_field[m + 1][n] > 0
                    and s.comp_field[m - 1][n] > 0
                    and s.comp_field[m - 1][n] == s.comp_field[m + 1][n]
                ):
                    possible_tiles.discard("|")
                if (
                    n < N - 1
                    and m < M - 1
                    and s.comp_field[m][n + 1] > 0
                    and s.comp_field[m + 1][n] > 0
                    and s.comp_field[m][n + 1] == s.comp_field[m + 1][n]
                ):
                    possible_tiles.discard("F")

            return possible_tiles

        def deduce(s: State) -> bool:
            nonlocal new_component_index

            q_len = len(s.queue)
            q_len_new = 0
            while q_len != q_len_new:
                q_len = len(s.queue)
                for _ in range(q_len):
                    m, n = s.queue.popleft()
                    possible_tiles = s.possible[(m, n)]
                    if len(possible_tiles) == 0:
                        # incorrect decision was taken in the backtracking step
                        return False
                    if len(possible_tiles) == 1:
                        # write in the tile
                        s.field[m][n] = possible_tiles.pop()
                        # update component for the field and possibly more fields if it connects 2 components
                        connects_left = n > 0 and s.field[m][n - 1] in {"-", "F", "L"}
                        connects_right = n < N - 1 and s.field[m][n + 1] in {
                            "-",
                            "7",
                            "J",
                        }
                        connects_down = m < M - 1 and s.field[m + 1][n] in {
                            "|",
                            "L",
                            "J",
                        }
                        connects_top = m > 0 and s.field[m - 1][n] in {"|", "F", "7"}

                        connections = set()
                        if connects_left:
                            connections.add((m, n - 1))
                        if connects_right:
                            connections.add((m, n + 1))
                        if connects_down:
                            connections.add((m + 1, n))
                        if connects_top:
                            connections.add((m - 1, n))

                        first_connection = (
                            None if len(connections) == 0 else connections.pop()
                        )
                        second_connection = (
                            None if len(connections) == 0 else connections.pop()
                        )

                        if first_connection and second_connection:  # 2 connections
                            c_1 = s.comp_field[first_connection[0]][first_connection[1]]
                            c_2 = s.comp_field[second_connection[0]][
                                second_connection[1]
                            ]
                            s.comp_field[m][n] = c_1
                            s.comp_map[c_1].add((m, n))
                            if c_1 != c_2:
                                for m_2, n_2 in s.comp_map[c_2]:
                                    s.comp_field[m_2][n_2] = c_1
                                    s.comp_map[c_1].add((m_2, n_2))
                                s.comp_map.pop(c_2)
                        elif (
                            first_connection and not second_connection
                        ):  # one connection
                            c_1 = s.comp_field[first_connection[0]][first_connection[1]]
                            s.comp_field[m][n] = c_1
                            s.comp_map[c_1].add((m, n))
                        else:  # no connection
                            s.comp_field[m][n] = new_component_index
                            s.comp_map[new_component_index] = {(m, n)}
                            new_component_index += 1

                        # drop it from unresolved
                        s.possible.pop((m, n))
                        # update neighbouring tiles possibilities
                        if n > 0 and (m, n - 1) in s.possible:
                            s.possible[(m, n - 1)] = find_possible_tiles(s, m, n - 1)
                        if n < N - 1 and (m, n + 1) in s.possible:
                            s.possible[(m, n + 1)] = find_possible_tiles(s, m, n + 1)
                        if m > 0 and (m - 1, n) in s.possible:
                            s.possible[(m - 1, n)] = find_possible_tiles(s, m - 1, n)
                        if m < M - 1 and (m + 1, n) in s.possible:
                            s.possible[(m + 1, n)] = find_possible_tiles(s, m + 1, n)
                    else:
                        s.queue.append((m, n))

                q_len_new = len(s.queue)

            return True

        def backtrack(s: State) -> State | None:

            is_valid = deduce(s)

            if not is_valid:
                return None

            if len(s.queue) == 0:
                return s

            # take a possible decision
            m, n = min(s.possible, key=lambda p: len(s.possible[p]))

            for t in s.possible[(m, n)]:
                child = s.copy()
                child.possible[(m, n)] = {t}
                solved = backtrack(child)
                if solved:
                    return solved
            return None

        unresolved_queue = deque()
        unresolved_possible_tiles = {}

        s = State(
            field=inp,
            queue=unresolved_queue,
            comp_field=components_field,
            comp_map=component_to_positions_map,
            possible=unresolved_possible_tiles,
        )

        for m in range(M):
            for n in range(N):
                if inp[m][n] == ".":
                    s.queue.append((m, n))
                    s.possible[(m, n)] = find_possible_tiles(s, m, n)

        result_s = backtrack(s)

        for line in result_s.comp_field:
            print(line)

        for line in result_s.field:
            print("".join(line))

        # how much time to print
        multipliers = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

        result = 0
        for m in range(M):
            for n in range(N):
                tile = result_s.field[m][n]
                if tile in multipliers:
                    result += multipliers[tile] * (1 + m + 1000 * n)

        return result


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=True, solve_test_task=True)
