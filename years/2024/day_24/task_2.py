"""
Solution for the day's puzzle
"""

import os
from typing import List
from utils.solver import Solver
from copy import deepcopy
import itertools
from tqdm import tqdm


class TodaySolver(Solver):
    """
    Contains input and solution for today
    """

    @staticmethod
    def get_z_result(original_variables, original_operations):
        variables = deepcopy(original_variables)
        operations = deepcopy(original_operations)
        while operations:
            operations_copy = deepcopy(operations)
            for a, o, b, r in operations_copy:
                if a in variables:
                    a_value = variables[a]
                else:
                    continue
                if b in variables:
                    b_value = variables[b]
                else:
                    continue

                if o == "AND":
                    variables[r] = a_value & b_value
                elif o == "OR":
                    variables[r] = a_value | b_value
                else:
                    # XOR
                    variables[r] = a_value ^ b_value

                operations.remove((a, o, b, r))
            if operations_copy == operations:
                return None

        z_values = {}
        for v, value in variables.items():
            if v.startswith("z"):
                z_values[int(v.replace("z", ""))] = value

        z_result = ""
        for i in range(len(z_values)):
            z_result += str(int(z_values[i]))

        return z_result[::-1]

    def solution(self, inp: List[str]):
        """Placeholder for the solution function"""

        original_variables = {}
        original_operations = set()
        for i, line in enumerate(inp):
            if line == "":
                gap = i
                break
            variable, value = line.split(": ")
            original_variables[variable] = bool(int(value))

        for i in range(gap + 1, len(inp)):
            line = inp[i]
            a, o, b, _, r = line.split(" ")
            original_operations.add((a, o, b, r))

        # compute target
        x_values = {}
        for v, value in original_variables.items():
            if v.startswith("x"):
                x_values[int(v.replace("x", ""))] = value

        x_result = ""
        for i in range(len(x_values)):
            x_result += str(int(x_values[i]))

        x_result = x_result[::-1]

        x_decimal = int(x_result, 2)

        y_values = {}
        for v, value in original_variables.items():
            if v.startswith("y"):
                y_values[int(v.replace("y", ""))] = value

        y_result = ""
        for i in range(len(y_values)):
            y_result += str(int(y_values[i]))

        y_result = y_result[::-1]

        y_decimal = int(y_result, 2)

        target_decimal = x_decimal + y_decimal
        target_binary = bin(target_decimal)[2:]

        # compute z
        z_result = TodaySolver.get_z_result(original_variables, original_operations)

        # find first incorrect index
        length = len(target_binary)
        for i in range(length):
            if target_binary[length - i - 1] != z_result[length - i - 1]:
                incorrect_index = i
                break

        # # Iterate over all possible 4x pairs of operations and swap outputs
        # # FIRST SWAP
        # operation_pairs = list(itertools.permutations(original_operations, 8))
        # for op1, op2, op3, op4, op5, op6, op7, op8 in tqdm(operation_pairs):
        #     a1, o1, b1, r1 = op1
        #     a2, o2, b2, r2 = op2
        #     a3, o3, b3, r3 = op3
        #     a4, o4, b4, r4 = op4
        #     a5, o5, b5, r5 = op5
        #     a6, o6, b6, r6 = op6
        #     a7, o7, b7, r7 = op7
        #     a8, o8, b8, r8 = op8

        #     # swap outputs
        #     swaped_operations = deepcopy(original_operations)
        #     swaped_operations.remove((a1, o1, b1, r1))
        #     swaped_operations.remove((a2, o2, b2, r2))
        #     swaped_operations.add((a1, o1, b1, r2))
        #     swaped_operations.add((a2, o2, b2, r1))

        #     swaped_operations.remove((a3, o3, b3, r3))
        #     swaped_operations.remove((a4, o4, b4, r4))
        #     swaped_operations.add((a3, o3, b3, r4))
        #     swaped_operations.add((a4, o4, b4, r3))

        #     swaped_operations.remove((a5, o5, b5, r5))
        #     swaped_operations.remove((a6, o6, b6, r6))
        #     swaped_operations.add((a5, o5, b5, r6))
        #     swaped_operations.add((a6, o6, b6, r5))

        #     swaped_operations.remove((a7, o7, b7, r7))
        #     swaped_operations.remove((a8, o8, b8, r8))
        #     swaped_operations.add((a7, o7, b7, r8))
        #     swaped_operations.add((a8, o8, b8, r7))

        #     # find if the first incorrect index is higher
        #     z_result = TodaySolver.get_z_result(original_variables, swaped_operations)
        #     if z_result is None:
        #         swaped_operations = deepcopy(original_operations)
        #         continue

        #     # is it correct now?
        #     if z_result == target_binary:
        #         print("op1", op1)
        #         print("op2", op2)
        #         print("op3", op3)
        #         print("op4", op4)
        #         print("op5", op5)
        #         print("op6", op6)
        #         print("op7", op7)
        #         print("op8", op8)
        #         return
        #     # swap back
        #     swaped_operations = deepcopy(original_operations)

        # rename some vertices for graph
        rename_mapping = {}
        for i, (a, o, b, r) in enumerate(original_operations):

            if (
                (a.startswith("x") and b.startswith("y"))
                or (a.startswith("y") and b.startswith("x"))
            ) and (not r.startswith("z")):
                rename_mapping[r] = f"{a}{o}{b}"

        for i, (a, o, b, r) in enumerate(original_operations):
            if r in rename_mapping:
                original_operations.remove((a, o, b, r))
                original_operations.add((a, o, b, rename_mapping[r]))
        for i, (a, o, b, r) in enumerate(original_operations):
            if a in rename_mapping:
                original_operations.remove((a, o, b, r))
                original_operations.add((rename_mapping[a], o, b, r))
        for i, (a, o, b, r) in enumerate(original_operations):
            if b in rename_mapping:
                original_operations.remove((a, o, b, r))
                original_operations.add((a, o, rename_mapping[b], r))

        # sort operations
        # parse numbers from each operation
        # import re

        # operation_indices = []
        # for o in original_operations:
        #     o_string = f"{o[0]} {o[1]} {o[2]} {o[3]}"
        #     if o_string == "knw OR hwq fjs":
        #         o_string = "22 knw OR hwq fjs"
        #     number = re.findall("(\d+)", o_string)[0]
        #     operation_indices.append(int(number))

        # sorted_operations = [
        #     x for _, x in sorted(zip(operation_indices, original_operations))
        # ]

        # sorting of the operations
        sorted_operations = []
        operations = deepcopy(original_operations)
        available_variables = set()
        for v in original_variables:
            available_variables.add(v)
        while operations:
            operations_copy = deepcopy(operations)
            for a, o, b, r in operations_copy:
                if a in available_variables and b in available_variables:
                    available_variables.add(r)
                    operations.remove((a, o, b, r))
                    sorted_operations.append((a, o, b, r))

        sorted_operations_2 = []
        for o in sorted_operations:
            a, o, b, r = o
            if ("AND" in b) or ("XOR" in b):
                sorted_operations_2.append((b, o, a, r))
            else:
                sorted_operations_2.append((a, o, b, r))

        with open(
            "/Users/marek.lipan/Desktop/Projects/AoC/years/2024/day_24/task_2_debug.txt",
            "w",
            encoding="utf-8",
        ) as f:
            for o in sorted_operations_2:
                f.write(f"{o[0]} {o[1]} {o[2]} {o[3]}\n")

        # import networkx as nx
        # import matplotlib.pyplot as plt

        # # Create a graph
        # G = nx.DiGraph()

        # # Add edges
        # for a, o, b, r in original_operations:
        #     G.add_edge(a, r)
        #     G.add_edge(b, r)

        # # Draw the graph
        # nx.draw(
        #     G,
        #     with_labels=True,
        #     node_color="lightblue",
        #     edge_color="gray",
        #     node_size=100,
        #     font_size=8,
        #     arrows=True,
        #     arrowstyle="-|>",
        #     arrowsize=8,
        # )
        # plt.show()

        # PAIRS SWAPPED:
        # z22 <-> hwq
        # z08 <-> thm
        # wss <-> wrm
        # z29 <-> gbs

        # result: gbs,hwq,thm,wrm,wss,z08,z22,z29

        return incorrect_index


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=True, solve_test_task=False)
