from pathlib import Path


def multiply_three_most_common_values(numbers: list[int]) -> int:
    sorted_numbers = _sort_by_count(numbers, reverse=True)
    return sorted_numbers[0] * sorted_numbers[1] * sorted_numbers[2]


def multiply_three_barest_values(numbers: list[int]) -> int:
    sorted_numbers = _sort_by_count(numbers, reverse=False)
    return sorted_numbers[0] * sorted_numbers[1] * sorted_numbers[2]


def _sort_by_count(numbers: list[int], *, reverse: bool) -> list[int]:
    return sorted(set(numbers), key=lambda value: numbers.count(value), reverse=reverse)


if __name__ in "__main__":
    input_file = (Path(__file__).parent / "input").read_text()
    input_value = [int(item) for item in input_file.split("\n") if item != ""]

    most_common = multiply_three_most_common_values(input_value)
    print(most_common)

    barest = multiply_three_barest_values(input_value)
    print(barest)
