import os

test_cases_1 = (
    (
        """#...#
.....
.....
.....
#...#""",
        1,
    ),
    (
        """.#..#
.....
.....
.#..#
.....""",
        1,
    ),
    (
        """.....
.....
.##..
.##..
.....""",
        1,
    ),
    (
        """#.###
.##.#
##.##
.#.#.
.##.#""",
        1,
    ),
    (
        """.##..
.##.#
.....
#.##.
..##.""",
        2,
    ),
    (
        """#.#.#
.....
#.#.#
.....
#.#.#""",
        5,
    ),
    (
        """#####
#####
#####
#####
#####""",
        30,
    ),
)
test_cases_2 = (
    (
        """.#...
....#
.....
#....
...#.""",
        1,
    ),
    (
        """..#..
.....
#...#
.....
..#..""",
        1,
    ),
    (
        """#..#..#
.......
.......
#..#..#
.......
.......
#..#..#""",
        6,
    ),
    (
        """..#....
....#..
.#....#
...#...
#....#.
..#....
....#..""",
        6,
    ),
    (
        """#.###
.##.#
##.##
.#.#.
.##.#""",
        5,
    ),
    (
        """#######
#######
#######
#######
#######
#######
#######""",
        196,
    ),
)

def rotated_coords(point: tuple[int, int], distance: int) -> list[list[list[int]]]:
    coords = []
    for d in range(1, distance + 1):
        coords.append([
            [point[0] + d, point[1] + distance - d], # +4, +1
            [point[0] - distance + d, point[1] + d], # -1, +4
            [point[0] - distance + 2 * d, point[1] + distance], # +4 -1, +4 +1
        ])
    coords = [c for c in coords if all([p[0] >= 0 and p[1] >= 0 for p in c])]
    return coords

def solution_part_1(raw_map: str) -> int:
    map = raw_map.split("\n")
    height = len(map)
    width = len(map[0])
    squares = 0
    for y, line in enumerate(map):
        for x, char in enumerate(line):
            if char == ".":
                continue
            for step in range(1, min(height - y, width - x)):
                if all(
                    [
                        c == "#"
                        for c in (
                            map[y + step][x],
                            line[x + step],
                            map[y + step][x + step],
                        )
                    ]
                ):
                    squares += 1

    return squares


def solution_part_2(raw_map: str) -> int:
    map = raw_map.split("\n")
    height = len(map)
    width = len(map[0])
    squares = 0
    squares_set = set()
    for y, line in enumerate(map):
        for x, char in enumerate(line):
            if char == ".":
                continue

            for distance in range(1, min(height, width)):
                rotations = rotated_coords((x, y), distance)
                for rotation in rotations:
                    try:
                        if all(
                                [map[ry][rx] == "#" for (rx, ry) in rotation]
                        ):
                            squares += 1
                            squares_set.add(
                                tuple((x,y) for (x, y) in sorted(rotation + [[x, y]]))
                            )
                    except IndexError:
                        pass

    return len(squares_set)


if __name__ == "__main__":
    for map, expected in test_cases_1:
        actual = solution_part_1(map)
        assert actual == expected, f"{actual} != {expected}"

    with open(os.path.join(os.path.dirname(__file__), "input.txt")) as f:
        my_input = f.read()

    print(solution_part_1(my_input))

    for map, expected in test_cases_2:
        actual = solution_part_2(map)
        assert actual == expected, f"{actual} != {expected}"

    print(solution_part_2(my_input))
