type Map = list[list[str]]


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
        if (
            map[idy][next_to] == "#"
            and idy + distance < len(map)
            and map[idy + distance][idx] == "#"
            and map[idy + distance][next_to] == "#"
        ):
            squares += 1
    return squares


def _count_rotated_squares_for_tree(map: Map, idx: int, idy: int) -> int:
    squares = 0
    for next_to_y in range(idy, len(map)):
        for next_to_x in range(idx + 1, len(map[0])):
            distance_y = next_to_y - idy
            distance_x = next_to_x - idx
            if (
                map[next_to_y][next_to_x] == "#"
                and idy + distance_x < len(map)
                and map[idy + distance_x][idx - distance_y] == "#"
                and next_to_y + distance_x < len(map)
                and map[next_to_y + distance_x][next_to_x - distance_y] == "#"
            ):
                squares += 1
    return squares


if __name__ in "__main__":
    # map = [
    #     list(row) for row in (Path(__file__).parent / "input").read_text().splitlines()
    # ]
    map = [
        list(row)
        for row in """
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
""".lstrip("\n").splitlines()
    ]

    squares = count_squares(map, rotated=True)
    print(squares)
