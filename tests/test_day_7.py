from day_7 import get_location, prepare_input

# def test_day_7_part_1():
#     assert part_1() == "1594"
#
#
# def test_day_7_part_2():
#     assert part_2() == (31, 47)


INPUT = [
    "A is at 10606,13707",
    "B is +17,-161 from A",
    "C is -91,+60 from D",
    "E is at 10379,13888",
    "G is +0,-0 from H",
    "SHOVEL is between F and C",
    "F is at 9960,13817",
    "D is between E and B",
]


def test_get_shovel_location():
    assert get_location("SHOVEL", prepare_input(INPUT)) == (10185, 13797)


def test_get_is_at_location():
    assert get_location("A", prepare_input(INPUT)) == (10606, 13707)
