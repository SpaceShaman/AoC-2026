import math
import os

from utils import get_input

INPUT = {
    light.split("-")[0]: light.split("-")[1].split(",")
    for light in get_input(day=6).splitlines()
}


type Lights = dict[str, list[str]]
type Grid = list[list[str]]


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
                output[con] = []
            if light_id not in output[con]:
                output[con].append(light_id)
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
            lights[key] = [v for v in value if v != light_id]
    return lights


def part_1() -> str:
    return get_middle_light_id(INPUT)


# def part_2() -> int:
#     return


def print_grid(grid: list[list[str]]):
    os.system("clear")
    for g in grid:
        print("".join(f"{gg!s:<{8}}" for gg in g))


def _get_grid(lights: Lights) -> list[list[str]]:
    grid_width = _get_grid_widht(lights)
    corners = [light_id for light_id, conn in lights.items() if len(conn) == 2]
    grid = [[corners[0]]]
    while lights:
        print_grid(grid)
        if len(grid[-1]) == grid_width:
            grid.append([_get_next_light(grid, lights)])
        else:
            grid[-1].append(_get_next_light(grid, lights))
        if len(grid) == grid_width and len(grid[-1]) == grid_width:
            break

    return grid


def _get_next_light(grid: Grid, lights: Lights) -> str:
    current_row = len(grid) - 1
    current_column = len(grid[-1])

    if len(grid[current_row]) == _get_grid_widht(lights):
        first_light_in_current_row = lights[grid[current_row][0]]
        return next(
            x for x in first_light_in_current_row if not _is_light_in_grid(grid, x)
        )

    last_light_in_current_row = lights[grid[current_row][-1]]

    if current_row == 0:
        return next(
            x
            for x in last_light_in_current_row
            if x not in grid[current_row] and len(lights[x]) < 4
        )

    return next(
        x
        for x in last_light_in_current_row
        if x in lights[grid[current_row - 1][current_column]]
        and not _is_light_in_grid(grid, x)
    )


def _is_light_in_grid(grid: Grid, light: str) -> bool:
    return any(light in row for row in grid)


def _get_grid_widht(lights: Lights) -> int:
    return int(math.sqrt(len(lights)))


if __name__ in "__main__":
    # print(part_1())

    lights = _prepare_lights(
        {
            "7": ["8"],
            "6": ["9", "8"],
            "1": ["4", "6"],
            "5": ["7", "6", "2"],
            "9": ["2", "4"],
            "3": ["1"],
            "8": ["3", "7"],
        }
    )

    print(lights)
    grid = _get_grid(lights)
    print_grid(grid)
