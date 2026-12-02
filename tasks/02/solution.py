import os
from itertools import cycle

test_cases_1 = (("roygbv", 11), ("vbgyor", 30), ("vvvvvv", 35))
test_cases_2 = (("rybryb", 32), ("vrvbvg", 33), ("groovyyoyo", 55), ("roygbvroygbvroygbv", 103))

WAYPOINTS_PATTERN = "roygbv"
LONGEST_WAYPOINTS_PATTERN = "rvbgyo"

def waypoints_generator():
    return cycle(WAYPOINTS_PATTERN)

def elongator_3000(program: str) -> str:
    return "".join(sorted(program, key=LONGEST_WAYPOINTS_PATTERN.index))


def solution_part_1(program: str) -> int:
    waypoints = waypoints_generator()
    next(waypoints)
    distance = 0
    for waypoint in program:
        while True:
            current_position = next(waypoints)
            distance += 1
            if current_position == waypoint:
                break

    return distance


def solution_part_2(program: str) -> int:
    return solution_part_1(elongator_3000(program))


if __name__ == "__main__":
    for program, expected in test_cases_1:
        actual = solution_part_1(program)
        assert actual == expected, f"{actual} != {expected}"

    for program, expected in test_cases_2:
        actual = solution_part_2(program)
        assert actual == expected, f"{actual} != {expected}"

    with open(os.path.join(os.path.dirname(__file__), "input.txt")) as f:
        my_input = f.read()

    print(solution_part_1(my_input))
    print(solution_part_2(my_input))
