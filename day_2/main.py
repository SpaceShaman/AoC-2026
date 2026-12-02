from pathlib import Path

WAYPOINTS = "roygbv"


def get_total_distance(program: str) -> int:
    distance = 0
    current_position = "r"
    for point in program:
        d = WAYPOINTS.index(point) - WAYPOINTS.index(current_position)
        if d == 0:
            distance += len(WAYPOINTS)
        elif d < 0:
            distance += len(WAYPOINTS) + d
        else:
            distance += d
        current_position = point
    return distance


if __name__ in "__main__":
    program = (Path(__file__).parent / "input").read_text().replace("\n", "")

    distance = get_total_distance(program)
    # distance = get_total_distance("vvvvvv")
    print(distance)
