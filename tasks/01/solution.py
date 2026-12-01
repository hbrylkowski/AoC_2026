import os
from collections import defaultdict
from functools import reduce

sample_input = [
    57,
    57,
    55,
    57,
    76,
    78,
    57,
    45,
    43,
    78,
    43,
    76,
    43,
    78,
    57,
    45,
    57,
    76,
    43,
    43,
    76,
]

sample_solution_part_1 = 186276
sample_solution_part_2 = 193050

def solution_part_1(numbers: list[int]) -> int:
    # yeah, I know about collections.Counter, but I want to have fun here
    counts: dict[int, int] = defaultdict(int)
    for number in numbers:
        counts[number] += 1

    top_3 = []

    for number, count in counts.items():
        for i, (top_number, top_count) in enumerate(top_3):
            if count < top_count:
                top_3.insert(i, (number, count))
                break
        else:
            top_3.append((number, count))

        top_3 = top_3[-3:]

    return reduce(lambda a, b: a*b[0], top_3, 1)

def solution_part_2(numbers: list[int]) -> int:
    # yeah, I know about collections.Counter, but I want to have fun here
    counts: dict[int, int] = defaultdict(int)
    for number in numbers:
        counts[number] += 1

    top_3 = []

    for number, count in counts.items():
        for i, (top_number, top_count) in enumerate(top_3):
            if count > top_count:
                top_3.insert(i, (number, count))
                break
        else:
            top_3.append((number, count))

        top_3 = top_3[-3:]

    return reduce(lambda a, b: a*b[0], top_3, 1)


if __name__ == "__main__":
    assert solution_part_1(sample_input) == sample_solution_part_1
    assert solution_part_2(sample_input) == sample_solution_part_2

    with open(os.path.join(os.path.dirname(__file__), "input.txt")) as f:
        my_input = [int(n) for n in f.read().splitlines()]

    print(solution_part_1(my_input))
    print(solution_part_2(my_input))
