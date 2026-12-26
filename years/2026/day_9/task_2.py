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
                new_line.append(".")
            components_field.append(new_line)

        new_component_index = 0
        circuit_tile_types = {"|", "-", "F", "7", "L", "J"}

        for m in range(M):
            for n in range(N):
                if inp[m][n] in circuit_tile_types and components_field[m][n] == ".":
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
                                and components_field[i - 1][j] == "."
                            ):
                                component_queue.append((i - 1, j))
                            if (
                                inp[i + 1][j] in circuit_tile_types
                                and components_field[i + 1][j] == "."
                            ):
                                component_queue.append((i + 1, j))
                        elif inp[i][j] == "-":
                            if (
                                inp[i][j - 1] in circuit_tile_types
                                and components_field[i][j - 1] == "."
                            ):
                                component_queue.append((i, j - 1))
                            if (
                                inp[i][j + 1] in circuit_tile_types
                                and components_field[i][j + 1] == "."
                            ):
                                component_queue.append((i, j + 1))
                        elif inp[i][j] == "F":
                            if (
                                inp[i][j + 1] in circuit_tile_types
                                and components_field[i][j + 1] == "."
                            ):
                                component_queue.append((i, j + 1))
                            if (
                                inp[i + 1][j] in circuit_tile_types
                                and components_field[i + 1][j] == "."
                            ):
                                component_queue.append((i + 1, j))
                        elif inp[i][j] == "7":
                            if (
                                inp[i][j - 1] in circuit_tile_types
                                and components_field[i][j - 1] == "."
                            ):
                                component_queue.append((i, j - 1))
                            if (
                                inp[i + 1][j] in circuit_tile_types
                                and components_field[i + 1][j] == "."
                            ):
                                component_queue.append((i + 1, j))
                        elif inp[i][j] == "L":
                            if (
                                inp[i][j + 1] in circuit_tile_types
                                and components_field[i][j + 1] == "."
                            ):
                                component_queue.append((i, j + 1))
                            if (
                                inp[i - 1][j] in circuit_tile_types
                                and components_field[i - 1][j] == "."
                            ):
                                component_queue.append((i - 1, j))
                        elif inp[i][j] == "J":
                            if (
                                inp[i][j - 1] in circuit_tile_types
                                and components_field[i][j - 1] == "."
                            ):
                                component_queue.append((i, j - 1))
                            if (
                                inp[i - 1][j] in circuit_tile_types
                                and components_field[i - 1][j] == "."
                            ):
                                component_queue.append((i - 1, j))

                    new_component_index += 1

        # deduce what can be deduced
        def deduce(
            field: list[list[str]], unresolved_queue: deque[tuple[int, int]]
        ) -> tuple[list[list[str]], deque[tuple[int, int]]]:
            nonlocal new_component_index

            q_len = len(unresolved_queue)
            q_len_reduced = True

            while q_len_reduced and q_len > 0:
                for _ in range(q_len):
                    m, n = unresolved_queue.popleft()

                    connects_left = n > 0 and inp[m][n - 1] in {"-", "F", "L"}
                    connects_right = n < N - 1 and inp[m][n + 1] in {"-", "7", "J"}
                    connects_down = m < M - 1 and inp[m + 1][n] in {"|", "L", "J"}
                    connects_top = m > 0 and inp[m - 1][n] in {"|", "F", "7"}

                    does_not_connect_left = n == 0 or inp[m][n - 1] in {
                        "#",
                        "7",
                        "J",
                        "|",
                    }
                    does_not_connect_right = n == N - 1 or inp[m][n + 1] in {
                        "#",
                        "F",
                        "L",
                        "|",
                    }
                    does_not_connect_down = m == M - 1 or inp[m + 1][n] in {
                        "#",
                        "F",
                        "7",
                        "-",
                    }
                    does_not_connect_top = m == 0 or inp[m - 1][n] in {
                        "#",
                        "L",
                        "J",
                        "-",
                    }

                    if (
                        connects_left + connects_right + connects_down + connects_top
                    ) < 2 and (
                        does_not_connect_left
                        + does_not_connect_right
                        + does_not_connect_down
                        + does_not_connect_top
                    ) < 2:
                        unresolved_queue.append((m, n))
                        continue

                    if (connects_left and connects_right) or (
                        does_not_connect_down and does_not_connect_top
                    ):
                        inp[m][n] = "-"
                    elif (connects_left and connects_down) or (
                        does_not_connect_right and does_not_connect_top
                    ):
                        inp[m][n] = "7"
                    elif (connects_left and connects_top) or (
                        does_not_connect_right and does_not_connect_down
                    ):
                        inp[m][n] = "J"
                    elif (connects_right and connects_down) or (
                        does_not_connect_left and does_not_connect_top
                    ):
                        inp[m][n] = "F"
                    elif (connects_right and connects_top) or (
                        does_not_connect_left and does_not_connect_down
                    ):
                        inp[m][n] = "L"
                    elif (connects_down and connects_top) or (
                        does_not_connect_left and does_not_connect_right
                    ):
                        inp[m][n] = "|"

                    # resolve components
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

                    if first_connection and second_connection:
                        c_1 = components_field[first_connection[0]][first_connection[1]]
                        c_2 = components_field[second_connection[0]][
                            second_connection[1]
                        ]
                        components_field[m][n] = c_1
                        component_to_positions_map[c_1].add((m, n))
                        if c_1 != c_2:
                            for m_2, n_2 in component_to_positions_map[c_2]:
                                components_field[m_2][n_2] = c_1
                                component_to_positions_map[c_1].add((m_2, n_2))
                            component_to_positions_map.pop(c_2)
                    elif first_connection and not second_connection:
                        c_1 = components_field[first_connection[0]][first_connection[1]]
                        components_field[m][n] = c_1
                        component_to_positions_map[c_1].add((m, n))
                    elif not first_connection and second_connection:
                        c_2 = components_field[second_connection[0]][
                            second_connection[1]
                        ]
                        components_field[m][n] = c_2
                        component_to_positions_map[c_2].add((m, n))
                    else:
                        components_field[m][n] = new_component_index
                        component_to_positions_map[new_component_index] = {(m, n)}
                        new_component_index += 1

                if len(unresolved_queue) < q_len:
                    q_len_reduced = True
                    q_len = len(unresolved_queue)
                else:
                    q_len_reduced = False

            return field, unresolved_queue

        unresolved_queue = deque()
        for m in range(M):
            for n in range(N):
                if inp[m][n] == ".":
                    unresolved_queue.append((m, n))

        def dfs_fill(
            field: list[list[str]], unresolved_queue: deque[tuple[int, int]]
        ) -> tuple[list[list[str]], deque[tuple[int, int]]]:
            nonlocal new_component_index

            field, unresolved_queue = deduce(field, unresolved_queue)

            if len(unresolved_queue) == 0:
                return field, unresolved_queue

            # take one of possible decisions for the next unresolved tile
            m, n = unresolved_queue.pop()
            possible_tiles = {"|", "-", "F", "7", "L", "J"}

            connects_left = n > 0 and field[m][n - 1] in {"-", "F", "L"}
            connects_right = n < N - 1 and field[m][n + 1] in {"-", "7", "J"}
            connects_down = m < M - 1 and field[m + 1][n] in {"|", "L", "J"}
            connects_top = m > 0 and field[m - 1][n] in {"|", "F", "7"}

            does_not_connect_left = n == 0 or field[m][n - 1] in {
                "#",
                "7",
                "J",
                "|",
            }
            does_not_connect_right = n == N - 1 or field[m][n + 1] in {
                "#",
                "F",
                "L",
                "|",
            }
            does_not_connect_down = m == M - 1 or field[m + 1][n] in {
                "#",
                "F",
                "7",
                "-",
            }
            does_not_connect_top = m == 0 or field[m - 1][n] in {
                "#",
                "L",
                "J",
                "-",
            }

            connection = None
            if connects_left:
                connection = (m, n - 1)
                possible_tiles -= {"|", "F", "L"}
            if connects_right:
                connection = (m, n + 1)
                possible_tiles -= {"|", "7", "J"}
            if connects_down:
                connection = (m + 1, n)
                possible_tiles -= {"-", "L", "J"}
            if connects_top:
                connection = (m - 1, n)
                possible_tiles -= {"-", "F", "7"}
            if does_not_connect_left:
                possible_tiles -= {"-", "7", "J"}
            if does_not_connect_right:
                possible_tiles -= {"-", "F", "L"}
            if does_not_connect_down:
                possible_tiles -= {"|", "F", "7"}
            if does_not_connect_top:
                possible_tiles -= {"|", "L", "J"}

            if connection:
                components_field[m][n] = components_field[connection[0]][connection[1]]
                component_to_positions_map[
                    components_field[connection[0]][connection[1]]
                ].add((m, n))
            else:
                components_field[m][n] = new_component_index
                component_to_positions_map[new_component_index] = {(m, n)}
                new_component_index += 1

            for t in possible_tiles:
                field[m][n] = t
                field, unresolved_queue = dfs_fill(
                    field=field, unresolved_queue=unresolved_queue
                )
                if len(unresolved_queue) == 0 and len(component_to_positions_map) == 1:
                    return field, unresolved_queue

            components_field[m][n] = "."
            if connection:
                component_to_positions_map[
                    components_field[connection[0]][connection[1]]
                ].remove((m, n))
            else:
                new_component_index -= 1
                component_to_positions_map.pop(new_component_index)

            field[m][n] = "."
            unresolved_queue.append((m, n))
            return field, unresolved_queue

        inp, unresolved_queue = dfs_fill(field=inp, unresolved_queue=unresolved_queue)

        # how much time to print
        multipliers = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

        result = 0
        for m in range(M):
            for n in range(N):
                tile = inp[m][n]
                if tile in multipliers:
                    result += multipliers[tile] * (1 + m + 1000 * n)

        for line in inp:
            print("".join(line))

        return result


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=False)
