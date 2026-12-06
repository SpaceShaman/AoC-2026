import pytest

from day_6 import _get_number_of_connections

# def test_day_1_part_1():
#     assert part_1() == 26346


# def test_day_2_part_2():
#     assert part_2() == 1965


@pytest.mark.parametrize(
    "light_id, expected",
    [
        ("7", 2),
        ("6", 4),
        ("1", 3),
        ("5", 3),
        ("9", 3),
        ("3", 2),
        ("8", 3),
    ],
)
def test_get_number_of_connections(light_id, expected):
    instruction = {
        "7": ["8"],
        "6": ["9", "8"],
        "1": ["4", "6"],
        "5": ["7", "6", "2"],
        "9": ["2", "4"],
        "3": ["1"],
        "8": ["3"],
    }
    assert _get_number_of_connections(instruction, light_id) == expected
