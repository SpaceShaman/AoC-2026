from utils import get_input

INPUT = {
    light.split("-")[0]: light.split("-")[1].split(",")
    for light in get_input(day=6).splitlines()
}


type Lights = dict[str, list[str]]


def get_middle_light_id(lights: Lights) -> str:
    while len(lights) > 1:
        for light_id in lights.copy():
            if _get_number_of_connections(lights, light_id) < 4:
                del lights[light_id]
        print(len(lights))
    return next(iter(lights.keys()))


def part_1() -> str:
    return get_middle_light_id(INPUT)


# def part_2() -> int:
#     return


def _get_number_of_connections(lights: Lights, light_id: str) -> int:
    connections = len(lights[light_id])
    local_lights = (
        value for key, value in lights.items() if key not in lights[light_id]
    )
    for con in local_lights:
        if light_id in con:
            connections += 1
    return connections


if __name__ in "__main__":
    print(part_1())
