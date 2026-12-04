import pytest

from day_3.main import count_squares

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
