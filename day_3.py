type Map = list[list[str]]

from utils import get_input

INPUT = [list(row) for row in get_input(day=3).splitlines()]


def count_squares(map: Map, rotated: bool = False) -> int:
    squares = 0
    for idy, y in enumerate(map):
        for idx, x in enumerate(y):
            if x != "#":
                continue
            if rotated:
                squares += _count_rotated_squares_for_tree(map, idx, idy)
            else:
                squares += _count_squares_for_tree(map, idx, idy)
    return squares


def _count_squares_for_tree(map: Map, idx: int, idy: int) -> int:
    squares = 0
    for next_to in range(idx + 1, len(map[0])):
        distance = next_to - idx

        if not _is_tree(map, next_to, idy):
            continue
        if not _is_tree(map, idx, idy + distance):
            continue
        if not _is_tree(map, next_to, idy + distance):
            continue

        squares += 1
    return squares


def _count_rotated_squares_for_tree(map: Map, idx: int, idy: int) -> int:
    squares = 0
    for next_to_y in range(idy, len(map)):
        for next_to_x in range(idx + 1, len(map[0])):
            distance_x = next_to_x - idx
            distance_y = next_to_y - idy

            if not _is_tree(map, next_to_x, next_to_y):
                continue
            if not _is_tree(map, idx - distance_y, idy + distance_x):
                continue
            if not _is_tree(map, next_to_x - distance_y, next_to_y + distance_x):
                continue

            squares += 1
    return squares


def _is_tree(map: Map, x: int, y: int) -> bool:
    return x < len(map[0]) and y < len(map) and x >= 0 and y >= 0 and map[y][x] == "#"


def part_1() -> int:
    return count_squares(INPUT, rotated=False)


def part_2() -> int:
    return count_squares(INPUT, rotated=True)


if __name__ in "__main__":
    print(part_1())
    print(part_2())
