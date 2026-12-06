from utils import get_input

INPUT = {
    light.split("-")[0]: light.split("-")[1].split(",")
    for light in get_input(day=6).splitlines()
}


type Lights = dict[str, list[str]]


def get_middle_light_id(lights: Lights) -> str:
    lights_with_four_connections = {}
    for light_id, connections in lights.items():
        if _get_number_of_connections(lights, light_id) == 4:
            lights_with_four_connections[light_id] = connections
    if len(lights_with_four_connections) > 1:
        return get_middle_light_id(lights_with_four_connections)
    return next(iter(lights_with_four_connections.keys()))


# def part_1() -> int:
#     return return


# def part_2() -> int:
#     return


def _get_number_of_connections(lights: Lights, light_id: str) -> int:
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
