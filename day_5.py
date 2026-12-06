from collections.abc import Generator, Iterable
from itertools import product

from utils import get_input

INPUT = get_input(day=5).replace("[", "").replace("]", "").split()


def get_sum_of_all_possible_numbers(buttons: list[str]) -> int:
    return sum({_get_buttons_output(b) for b in _all_possible_combinations(buttons)})


def _get_buttons_output(buttons: Iterable[str]) -> int:
    output = 0
    for button in buttons:
        output = _press_button(output, button)
    return output


def _press_button(value: int, button: str) -> int:
    if button.startswith("*"):
        return value * int(button[1:])
    elif button.startswith("/"):
        return value // int(button[1:])
    elif "->" in button:
        old, new = button.split("->")
        return int(str(value).replace(old, new))
    elif button == "oct":
        return int(str(oct(value))[2:])
    elif button == "bksp":
        return int(str(value)[:-1] or 0)
    else:
        return int(f"{value}{button}")


def _all_possible_combinations(
    buttons: list[str],
) -> Generator[tuple[str, ...]]:
    yield from product(buttons, repeat=1)
    yield from product(buttons, repeat=2)
    yield from product(buttons, repeat=3)


def part_1() -> int:
    return get_sum_of_all_possible_numbers(INPUT)


# def part_2() -> int:
#     return


if __name__ in "__main__":
    print(part_1())
    # print(part_2())
