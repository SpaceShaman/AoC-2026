from day_7 import get_location, part_1, prepare_input


def test_day_7_part_1():
    assert part_1() == (13317, 17582)


# def test_day_7_part_2():
#     assert part_2() == (31, 47)


INPUT = prepare_input(
    [
        "A is at 10606,13707",
        "B is +17,-161 from A",
        "C is -91,+60 from D",
        "E is at 10379,13888",
        "G is +0,-0 from H",
        "SHOVEL is between F and C",
        "F is at 9960,13817",
        "D is between E and B",
    ]
)


def test_get_shovel_location():
    assert get_location("SHOVEL", INPUT) == (10185, 13797)


def test_get_is_at_location():
    assert get_location("A", INPUT) == (10606, 13707)


def test_get_additive_location():
    assert get_location("B", INPUT) == (10623, 13546)


def test_betwen_locations():
    assert get_location("D", INPUT) == (10501, 13717)
