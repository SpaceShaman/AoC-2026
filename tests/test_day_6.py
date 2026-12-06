import pytest

from day_6 import (
    _get_number_of_connections,
    _prepare_lights,
    get_middle_light_id,
    part_1,
)


def test_day_6_part_1():
    assert part_1() == "1594"


# def test_day_6_part_2():
#     assert part_2() == 1965


INPUT = {
    "7": {"8"},
    "6": {"9", "8"},
    "1": {"4", "6"},
    "5": {"7", "6", "2"},
    "9": {"2", "4"},
    "3": {"1"},
    "8": {"3", "7"},
}


def test_prepare_lights():
    assert _prepare_lights(INPUT) == {
        "7": {"5", "8"},
        "6": {"9", "1", "5", "8"},
        "1": {"4", "3", "6"},
        "5": {"7", "2", "6"},
        "9": {"2", "4", "6"},
        "3": {"1", "8"},
        "8": {"7", "3", "6"},
        "4": {"1", "9"},
        "2": {"9", "5"},
    }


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
    assert _get_number_of_connections(INPUT, light_id) == expected


def test_get_middle_light_id():
    assert get_middle_light_id(INPUT) == "6"
