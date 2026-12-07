from day_6 import _get_coordinates, _prepare_lights, get_middle_light_id, part_1, part_2


def test_day_6_part_1():
    assert part_1() == "1594"


def test_day_6_part_2():
    assert part_2() == (31, 47)


INPUT = {
    "7": ["8"],
    "6": ["9", "8"],
    "1": ["4", "6"],
    "5": ["7", "6", "2"],
    "9": ["2", "4"],
    "3": ["1"],
    "8": ["3", "7"],
}


def test_prepare_lights():
    assert _prepare_lights(INPUT) == {
        "7": ["8", "5"],
        "6": ["9", "8", "1", "5"],
        "1": ["4", "6", "3"],
        "5": ["7", "6", "2"],
        "9": ["2", "4", "6"],
        "3": ["1", "8"],
        "8": ["3", "7", "6"],
        "4": ["1", "9"],
        "2": ["5", "9"],
    }


def test_get_middle_light_id():
    assert get_middle_light_id(INPUT) == "6"


def test_get_coordinates():
    grid = [
        ["7", "8", "3"],
        ["5", "6", "1"],
        ["2", "9", "4"],
    ]
    assert _get_coordinates(grid, "1") == (2, 1)
