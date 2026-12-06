import pytest

from day_4 import (
    get_fewest_number_of_instructions,
    get_total_required_instructions,
    part_1,
    part_2,
)


def test_day_1_part_1():
    assert part_1() == 8005


def test_day_2_part_2():
    assert part_2() == 1965


BARCODES = [
    ("rgbrgbrgbr", 3),
    ("?rv", 2),
    ("o??v???y", 5),
    ("??bg?v??", 4),
    ("??b?????", 1),
    ("???", 1),
    ("rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r", 16),
]


@pytest.mark.parametrize("code, expected", BARCODES)
def test_get_total_instructions(code, expected):
    assert get_fewest_number_of_instructions(code) == expected


def test_get_total_number_of_required_instructions():
    assert get_total_required_instructions([code[0] for code in BARCODES]) == 32
