from pathlib import Path


def multiply_three_most_common_values(numbers: list[int]) -> int:
    sorted_numbers = sorted(
        set(numbers), key=lambda value: numbers.count(value), reverse=True
    )
    return sorted_numbers[0] * sorted_numbers[1] * sorted_numbers[2]


if __name__ in "__main__":
    input_file = (Path(__file__).parent / "input").read_text()
    input_value = [int(item) for item in input_file.split("\n") if item != ""]

    output = multiply_three_most_common_values(input_value)
    print(output)
