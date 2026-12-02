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

    @staticmethod
    def get_next_secret_number(secret_number: int) -> int:
        number = secret_number * 64
        secret_number = number ^ secret_number
        secret_number = secret_number % 16777216

        number = secret_number // 32
        secret_number = number ^ secret_number
        secret_number = secret_number % 16777216

        number = secret_number * 2048
        secret_number = number ^ secret_number
        secret_number = secret_number % 16777216

        return secret_number

    def solution(self, inp: List[str]):
        """Placeholder for the solution function"""

        sequence_dict = {}
        all_unique_sequences = set()

        for i, s in enumerate(inp):
            secret_number = int(s)

            sequence_dict[i] = {}

            prices = []
            for _ in range(2000):
                secret_number = TodaySolver.get_next_secret_number(secret_number)
                prices.append(secret_number % 10)

            p0 = prices[0]
            p1 = prices[1]
            p2 = prices[2]
            p3 = prices[3]

            for p4 in prices[4:]:

                sequence = (p1 - p0, p2 - p1, p3 - p2, p4 - p3)

                if sequence not in sequence_dict[i]:
                    sequence_dict[i][sequence] = p4

                if sequence not in all_unique_sequences:
                    all_unique_sequences.add(sequence)

                p0, p1, p2, p3 = p1, p2, p3, p4

        result = 0
        for sequence in all_unique_sequences:
            b = 0
            for i in range(len(inp)):
                b += sequence_dict[i].get(sequence, 0)
            result = max(result, b)

        return result


today_solver = TodaySolver(os.path.realpath(__file__))
today_solver.solve_and_print_result(solve_main_task=True)
