from utils import get_input

INPUT = {
    light.split("-")[0]: light.split("-")[1].split(",")
    for light in get_input(day=6).splitlines()
}


# def part_1() -> int:
#     return return


# def part_2() -> int:
#     return


def _get_number_of_connections(lights: dict[str, list[str]], light_id: str) -> int:
    connections = len(lights[light_id])
    for con in lights.values():
        if light_id in con:
            connections += 1
    return connections


if __name__ in "__main__":
    # print(part_1())
    input = {
        "7": ["8"],
        "6": ["9", "8"],
        "1": ["4", "6"],
        "5": ["7", "6", "2"],
        "9": ["2", "4"],
        "3": ["1"],
        "8": ["3"],
    }
    connections = _get_number_of_connections(input, "7")
    print(connections)
