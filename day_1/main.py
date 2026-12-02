from math import prod
from pathlib import Path


def multiply_three_most_common_values(numbers: list[int]) -> int:
    return prod(_sort_by_count(numbers, reverse=True)[:3])


def multiply_three_barest_values(numbers: list[int]) -> int:
    return prod(_sort_by_count(numbers, reverse=False)[:3])


def _sort_by_count(numbers: list[int], *, reverse: bool) -> list[int]:
    return sorted(set(numbers), key=lambda value: numbers.count(value), reverse=reverse)


if __name__ in "__main__":
    numbers = [
        int(line)
        for line in (Path(__file__).parent / "input").read_text().splitlines()
        if line != ""
    ]

    most_common = multiply_three_most_common_values(numbers)
    print(most_common)

    barest = multiply_three_barest_values(numbers)
    print(barest)
