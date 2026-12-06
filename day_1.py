from math import prod

from utils import get_input

INPUT = [int(line) for line in get_input(day=1).splitlines() if line != ""]


def multiply_three_most_common_values(numbers: list[int]) -> int:
    return prod(_sort_by_count(numbers, reverse=True)[:3])


def multiply_three_barest_values(numbers: list[int]) -> int:
    return prod(_sort_by_count(numbers, reverse=False)[:3])


def _sort_by_count(numbers: list[int], *, reverse: bool) -> list[int]:
    return sorted(set(numbers), key=lambda value: numbers.count(value), reverse=reverse)


def part_1() -> int:
    return multiply_three_most_common_values(INPUT)


def part_2() -> int:
    return multiply_three_barest_values(INPUT)


if __name__ in "__main__":
    print(part_1())
    print(part_2())
