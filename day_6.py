import math

from utils import get_input

INPUT = {
    light.split("-")[0]: light.split("-")[1].split(",")
    for light in get_input(day=6).splitlines()
}


type Lights = dict[str, list[str]]
type Grid = list[list[str]]


def get_middle_light_id(lights: Lights, lights_prepared: bool = False) -> str:
    grid = _get_grid(_prepare_lights(lights))
    grid_center = int((len(grid) - 1) / 2)
    return grid[grid_center][grid_center]


def _prepare_lights(lights: Lights) -> Lights:
    output = lights.copy()
    for light_id, connections in lights.items():
        for con in connections:
            if con not in output:
                output[con] = []
            if light_id not in output[con]:
                output[con].append(light_id)
    return output


def _get_grid(lights: Lights, rotation: int = 0) -> list[list[str]]:
    grid_width = _get_grid_widht(lights)
    corners = [light_id for light_id, conn in lights.items() if len(conn) == 2]
    grid = [[corners[rotation]]]
    while lights:
        if len(grid[-1]) == grid_width:
            grid.append([_get_next_light(grid, lights)])
        else:
            grid[-1].append(_get_next_light(grid, lights))
        if len(grid) == grid_width and len(grid[-1]) == grid_width:
            break

    return grid


def _get_coordinates(grid: Grid, light: str) -> tuple[int, int]:
    for y, row in enumerate(grid):
        for x, l in enumerate(row):
            if l == light:
                return x, y
    raise ValueError("Not found")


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


def part_1() -> str:
    return get_middle_light_id(INPUT)


def part_2() -> tuple[int, int]:
    for rotation in range(4):
        grid = _get_grid(_prepare_lights(INPUT), rotation)
        # print_grid(grid)
        expected_coord_1 = (30, 47)
        expected_coord_2 = (59, 29)
        expected_coord_3 = (35, 56)
        coord_1 = _get_coordinates(grid, "1")
        coord_2 = _get_coordinates(grid, "2")
        coord_3 = _get_coordinates(grid, "3")
        print(coord_2[1] - coord_1[1])
        print(expected_coord_2[1] - expected_coord_1[1])
        print("---------")
        print(coord_2[0] - coord_1[0])
        print(expected_coord_2[0] - expected_coord_1[0])
        print("---------")
        print(coord_3[1] - coord_1[1])
        print(expected_coord_3[1] - expected_coord_1[1])
        print("---------")
        print(coord_3[0] - coord_1[0])
        print(expected_coord_3[0] - expected_coord_1[0])
        print()
        if (
            coord_2[1] - coord_1[1] == expected_coord_2[1] - expected_coord_1[1]
            and coord_2[0] - coord_1[0] == expected_coord_2[0] - expected_coord_1[0]
        ):
            final_coord = _get_coordinates(grid, "2026")
            return expected_coord_1[1] - coord_1[1] + final_coord[1], expected_coord_1[
                0
            ] - coord_1[0] + final_coord[0]
    return (0, 0)


def print_grid(grid: list[list[str]]):
    # os.system("clear")
    for g in grid:
        print("".join(f"{gg!s:<{8}}" for gg in g))


if __name__ in "__main__":
    # print(part_1())
    print(part_2())

    # lights = _prepare_lights(
    #     {
    #         "7": ["8"],
    #         "6": ["9", "8"],
    #         "1": ["4", "6"],
    #         "5": ["7", "6", "2"],
    #         "9": ["2", "4"],
    #         "3": ["1"],
    #         "8": ["3", "7"],
    #     }
    # )
    #
    # print(lights)
    # for rotation in range(4):
    #     grid = _get_grid(lights, rotation)
    #     print_grid(grid)
    #     print("--------------------")
    # # coord = _get_coordinates(grid, "1")
    # # print(coord)
