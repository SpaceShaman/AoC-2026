from day_5 import _press_button

# def test_day_1_part_1():
#     assert part_1() == 8005
#
#
# def test_day_2_part_2():
#     assert part_2() == 1965


def test_append():
    assert _press_button(4, "3") == 43


def test_multiplie():
    assert _press_button(3, "*3") == 9


def test_divide():
    assert _press_button(9, "/3") == 3


def test_replace():
    assert _press_button(101, "1->8") == 808


def test_octal():
    assert _press_button(123, "oct") == 173
    assert _press_button(173, "oct") == 255


def test_bksp():
    assert _press_button(123, "bksp") == 12
    assert _press_button(1, "bksp") == 0
