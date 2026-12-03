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
        if (
            map[idy][next_to] == "#"
            and idy + next_to <= len(map[0])
            and map[idy + next_to][idx] == "#"
            and map[idy + next_to][next_to] == "#"
        ):
            squares += 1
    return squares


if __name__ in "__main__":
    # map = [
    #     list(row) for row in (Path(__file__).parent / "input").read_text().splitlines()
    # ]
    map = [
        list(row)
        for row in """.#..#
.....
.....
.#..#
.....
""".splitlines()
    ]
    squares = count_squares(map)
    print(squares)
