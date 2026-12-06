from utils import get_input

INPUT = {
    light.split("-")[0]: light.split("-")[1].split(",")
    for light in get_input(day=6).splitlines()
}


type Lights = dict[str, list[str]]


def get_middle_light_id(lights: Lights) -> str:
    while len(lights) > 1:
        lights_copy = lights.copy()
        for light_id in lights_copy:
            if _get_number_of_connections(lights_copy, light_id) < 4:
                _delete_light(lights, light_id)
    return next(iter(lights.keys()))


def _get_number_of_connections(lights: Lights, light_id: str) -> int:
    connections = len(lights[light_id])
    for con in (value for key, value in lights.items() if key not in lights[light_id]):
        if light_id in con:
            connections += 1
    return connections


def _delete_light(lights: Lights, light_id: str) -> Lights:
    del lights[light_id]
    for key, value in lights.items():
        if light_id in value:
            lights[key] = [v for v in value if v != light_id]
    return lights


def part_1() -> str:
    return get_middle_light_id(INPUT)


# def part_2() -> int:
#     return


if __name__ in "__main__":
    print(part_1())
