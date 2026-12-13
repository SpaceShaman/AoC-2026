from utils import get_input

INPUT = get_input(day=7).splitlines()


def get_location(key: str, instructions: list[str]) -> tuple[int, int]:
    instruction = _get_instruction(key, instructions)
    if not instruction.startswith(key):
        return _get_reverse_location(key, instruction, instructions)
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
    for instruction in instructions:
        if f" {key}" in instruction:
            return instruction
    raise ValueError


def _get_reverse_location(
    key: str, instruction: str, instructions: list[str]
) -> tuple[int, int]:
    splited_ins = instruction.split()
    keys = [splited_ins[0], splited_ins[-3], splited_ins[-1]]
    first_cords = get_location(keys[0], instructions)
    if key == keys[2]:
        second_codrs = get_location(keys[1], instructions)
        return (
            int(2 * first_cords[0] - second_codrs[0]),
            int(2 * first_cords[1] - second_codrs[1]),
        )
    else:
        second_codrs = get_location(keys[2], instructions)
        return (
            int(-second_codrs[0] + 2 * first_cords[0]),
            int(-second_codrs[1] + 2 * first_cords[1]),
        )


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
