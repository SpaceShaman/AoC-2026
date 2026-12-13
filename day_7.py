from utils import get_input

INPUT = get_input(day=7).splitlines()


def get_location(key: str, instructions: list[str]) -> tuple[int, int]:
    # if key not in instructions:
    #     for k, ins in instructions.items():
    #         if key in ins:
    #             return _get_reverse_location(key, (k, ins))
    instruction = _get_instruction(key, instructions)
    if "at" in instruction:
        return _get_at_location(instruction)
    if "+" in instruction or "-" in instruction:
        return _get_additive_location(instruction, instructions)
    if "between" in instruction:
        return _get_between_location(instruction, instructions)
    raise ValueError


def _get_instruction(key: str, instructions: list[str]) -> str:
    for instruction in instructions:
        if instruction.startswith(f"{key} is "):
            return instruction
    return ""


def _get_reverse_location(key: str, instruction: tuple[str, str]) -> tuple[int, int]:
    keys = [instruction[0]]
    splited_ins = instruction[1].split()
    keys.append(splited_ins[-1])
    keys.append(splited_ins[-3])
    print(keys)
    return 0, 0


def _get_at_location(instruction: str) -> tuple[int, int]:
    cords = instruction.split()[-1].split(",")
    return int(cords[0]), int(cords[1])


def _get_additive_location(
    instruction: str, instructions: list[str]
) -> tuple[int, int]:
    splited_ins = instruction.split()
    from_cords = get_location(splited_ins[-1], instructions)
    additives = splited_ins[2].split(",")
    if "-" in additives[0]:
        x = from_cords[0] - int(additives[0][1:])
    else:
        x = from_cords[0] + int(additives[0][1:])
    if "-" in additives[1]:
        y = from_cords[1] - int(additives[1][1:])
    else:
        y = from_cords[1] + int(additives[1][1:])
    return x, y


def _get_between_location(instruction: str, instructions: list[str]) -> tuple[int, int]:
    splited_ins = instruction.split()
    first_cords = get_location(splited_ins[-3], instructions)
    second_cords = get_location(splited_ins[-1], instructions)
    return (
        int(first_cords[0] - (first_cords[0] - second_cords[0]) / 2),
        int(first_cords[1] - (first_cords[1] - second_cords[1]) / 2),
    )


def part_1() -> tuple[int, int]:
    return get_location("SHOVEL", INPUT)


def part_2() -> tuple[int, int]:
    return get_location("X", INPUT)


if __name__ in "__main__":
    # print(part_1())
    print(part_2())
