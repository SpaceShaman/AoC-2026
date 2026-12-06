from utils import get_input

INPUT = {
    light.split("-")[0]: set(light.split("-")[1].split(","))
    for light in get_input(day=6).splitlines()
}


type Lights = dict[str, set[str]]


def get_middle_light_id(lights: Lights, lights_prepared: bool = False) -> str:
    if not lights_prepared:
        lights = _prepare_lights(lights)
    lights_copy = lights.copy()
    for light_id in lights_copy:
        if _get_number_of_connections(lights_copy, light_id) < 4:
            _delete_light(lights, light_id)
    if len(lights) > 1:
        get_middle_light_id(lights, True)
    return next(iter(lights))


def _prepare_lights(lights: Lights) -> Lights:
    output = lights.copy()
    for light_id, connections in lights.items():
        for con in connections:
            if con not in output:
                output[con] = set()
            output[con].add(light_id)
    return output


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
            lights[key] = {v for v in value if v != light_id}
    return lights


def part_1() -> str:
    return get_middle_light_id(INPUT)


# def part_2() -> int:
#     return


if __name__ in "__main__":
    print(part_1())
