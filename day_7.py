from utils import get_input

INPUT = get_input(day=7).splitlines()


def prepare_input(input: list[str]):
    return {
        instruction.split(" is ")[0]: instruction.split(" is ")[1]
        for instruction in input
    }


def get_location(key: str, instructions: dict[str, str]) -> tuple[int, int]:
    if key not in instructions:
        return 0, 0
    ins = instructions[key]
    if "at" in ins:
        return _get_at_location(ins)
    if "+" in ins or "-" in ins:
        return _get_additive_location(ins, instructions)
    if "between" in ins:
        return _get_between_location(ins, instructions)
    raise ValueError


def _get_at_location(instruction: str) -> tuple[int, int]:
    cords = instruction.split()[-1].split(",")
    return int(cords[0]), int(cords[1])


def _get_additive_location(
    instruction: str, instructions: dict[str, str]
) -> tuple[int, int]:
    splited_ins = instruction.split()
    from_cords = get_location(splited_ins[-1], instructions)
    additives = splited_ins[0].split(",")
    if "-" in additives[0]:
        x = from_cords[0] - int(additives[0][1:])
    else:
        x = from_cords[0] + int(additives[0][1:])
    if "-" in additives[1]:
        y = from_cords[1] - int(additives[1][1:])
    else:
        y = from_cords[1] + int(additives[1][1:])
    return x, y


def _get_between_location(
    instruction: str, instructions: dict[str, str]
) -> tuple[int, int]:
    splited_ins = instruction[len("between ") :].split(" and ")
    first_cords = get_location(splited_ins[0], instructions)
    second_cords = get_location(splited_ins[1], instructions)
    return (
        int(first_cords[0] - (first_cords[0] - second_cords[0]) / 2),
        int(first_cords[1] - (first_cords[1] - second_cords[1]) / 2),
    )


def part_1() -> tuple[int, int]:
    return get_location("SHOVEL", prepare_input(INPUT))


def part_2() -> tuple[int, int]:
    return get_location("X", prepare_input(INPUT))


if __name__ in "__main__":
    # print(part_1())
    print(part_2())
