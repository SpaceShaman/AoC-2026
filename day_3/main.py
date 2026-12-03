# from pathlib import Path


type Map = list[list[str]]


def count_squares(map: Map) -> int:
    squares = 0
    for idy, y in enumerate(map):
        for idx, x in enumerate(y):
            if x != "#":
                continue
            squares += _count_squares_for_tree(map, idx, idy)
    return squares


def _count_squares_for_tree(map: Map, idx: int, idy: int) -> int:
    squares = 0
    for next_to in range(idx + 1, len(map[0])):
        distance = next_to - idx
        if (
            map[idy][next_to] == "#"
            and idy + distance < len(map[0])
            and map[idy + distance][idx] == "#"
            and map[idy + distance][next_to] == "#"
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
    squares = count_squares(map)
    print(squares)
