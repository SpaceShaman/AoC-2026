import pytest

from day_4.main import _get_total_instructions, get_total_required_instructions

BARCODES = [
    ("rgbrgbrgbr", 3),
    # ("?rv", 2),
    # ("o??v???y", 5),
    # ("??bg?v??", 4),
    # ("??b?????", 1),
    # ("???", 1),
]


@pytest.mark.parametrize("code, expected", BARCODES)
def test_get_total_instructions(code, expected):
    assert _get_total_instructions(code) == expected


def test_get_total_number_of_required_instructions():
    assert get_total_required_instructions([code[0] for code in BARCODES]) == 16
