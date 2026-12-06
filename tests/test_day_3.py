import pytest

from day_3 import count_squares, part_1, part_2


def test_day_1_part_1():
    assert part_1() == 309


def test_day_2_part_2():
    assert part_2() == 1321


TESTDATA = [
    (
        """
#...#
.....
.....
.....
#...#
""",
        1,
    ),
    (
        """
.#..#
.....
.....
.#..#
.....
""",
        1,
    ),
    (
        """
.....
.....
.##..
.##..
.....
""",
        1,
    ),
    (
        """
#.###
.##.#
##.##
.#.#.
.##.#
""",
        1,
    ),
    (
        """
#..#
.##.
.##.
#..#
""",
        2,
    ),
    (
        """
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
""",
        2,
    ),
    (
        """
#.#.#
.....
#.#.#
.....
#.#.#
""",
        5,
    ),
    (
        """
#####
#####
#####
#####
#####
""",
        30,
    ),
]


@pytest.mark.parametrize("data, expected", TESTDATA)
def test_count_squares(data: str, expected: int):
    map = [list(row) for row in data.lstrip("\n").splitlines()]

    assert count_squares(map) == expected


ROTATED_TESTDATA = [
    (
        """
#...#
.....
.....
.....
#...#
""",
        1,
    ),
    (
        """
.#...
....#
.....
#....
...#.
""",
        1,
    ),
    (
        """
..#..
.....
#...#
.....
..#..
""",
        1,
    ),
    (
        """
....#..
.......
#......
.......
......#
.......
..#....
""",
        1,
    ),
    (
        """
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
""",
        6,
    ),
    (
        """
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
""",
        6,
    ),
    (
        """
#.###
.##.#
##.##
.#.#.
.##.#
""",
        5,
    ),
    (
        """
#######
#######
#######
#######
#######
#######
#######
""",
        196,
    ),
]


@pytest.mark.parametrize("data, expected", ROTATED_TESTDATA)
def test_count_rotated_squares(data: str, expected: int):
    map = [list(row) for row in data.lstrip("\n").splitlines()]

    assert count_squares(map, rotated=True) == expected
