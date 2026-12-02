from pathlib import Path

WAYPOINTS = "roygbv"
WAYPOINTS_LEN = len(WAYPOINTS)


def get_total_distance(program: str) -> int:
    distance = 0
    current_position = "r"
    for destination in program:
        distance += _get_distance(current_position, destination)
        current_position = destination
    return distance


def get_longest_distance(program: str) -> int:
    return get_total_distance(_rearrange(program))


def _rearrange(program: str) -> str:
    rearranged = ""
    program_list = list(program)
    current_position = "r"
    for i in range(len(program)):
        sorted_program = sorted(
            program_list,
            key=lambda point: _get_distance(current_position, point),
        )
        current_position = sorted_program[-1]
        program_list.remove(current_position)
        rearranged += current_position
    return rearranged


def _get_distance(current_position: str, destination: str) -> int:
    d = WAYPOINTS.index(destination) - WAYPOINTS.index(current_position)
    if d == 0:
        return WAYPOINTS_LEN
    elif d < 0:
        return WAYPOINTS_LEN + d
    else:
        return d


if __name__ in "__main__":
    program = (Path(__file__).parent / "input").read_text().replace("\n", "")

    distance = get_total_distance(program)
    print(distance)

    distance = get_longest_distance(program)
    print(distance)
