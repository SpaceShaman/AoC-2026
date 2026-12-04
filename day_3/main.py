from dataclasses import dataclass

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


@dataclass(frozen=True)
class Corner:
    x: int
    y: int

    def is_correct(self, map: Map) -> bool:
        return self.x < len(map[0]) and self.y < len(map)


def _count_rotated_squares_for_tree(map: Map, idx: int, idy: int) -> int:
    squares = 0
    for next_to_y in range(idy, len(map)):
        for next_to_x in range(idx + 1, len(map[0])):
            distance_x = next_to_x - idx
            distance_y = next_to_y - idy

            right_top = Corner(next_to_x, next_to_y)
            if not right_top.is_correct(map):
                continue
            left_bottom = Corner(idx - distance_y, idy + distance_x)
            if not left_bottom.is_correct(map):
                continue
            right_bottom = Corner(next_to_x - distance_y, next_to_y + distance_x)
            if not right_bottom.is_correct(map):
                continue

            if (
                map[right_top.y][right_top.x] == "#"
                and map[left_bottom.y][left_bottom.x] == "#"
                and map[right_bottom.y][right_bottom.x] == "#"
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
#.###
.##.#
##.##
.#.#.
.##.#
""".lstrip("\n").splitlines()
    ]

    squares = count_squares(map, rotated=True)
    print(squares)
