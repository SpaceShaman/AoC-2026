from pathlib import Path


def multiply_three_most_common_values(numbers: list[int]) -> int:
    counted = {}
    for number in numbers:
        if counted.get(number) is not None:
            counted[number] += 1
        else:
            counted[number] = 0
    sorted_values = sorted(counted.items(), key=lambda item: item[1], reverse=True)
    return sorted_values[0][0] * sorted_values[1][0] * sorted_values[2][0]


if __name__ in "__main__":
    input_file = (Path(__file__).parent / "input").read_text()
    input_value = [int(item) for item in input_file.split("\n") if item != ""]

    output = multiply_three_most_common_values(input_value)
    print(output)
