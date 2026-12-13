import operator
import re

from utils import get_input

INPUT = get_input(day=7).splitlines()


def get_location(key: str, instructions: list[str]) -> tuple[int, int]:
    instruction = _get_instruction(key, instructions)
    ins_keys = _get_keys(instruction)
    known_locations = {}
    for ins in instructions:
        keys = _get_keys(ins)
        if "is at" in ins:
            known_locations[keys[0]] = _get_at_location(ins)
    while True:
        for ins in [i for i in instructions if i not in known_locations]:
            if "+" in ins or "-" in ins:
                keys = _get_keys(ins)
                if keys[-1] in known_locations:
                    known_locations[keys[0]] = _get_additive_location(
                        ins, known_locations[keys[-1]]
                    )
                elif keys[0] in known_locations:
                    known_locations[keys[-1]] = _get_additive_location(
                        ins, known_locations[keys[0]]
                    )
            if "between" in ins:
                keys = _get_keys(ins)
                if keys[1] in known_locations and keys[2] in known_locations:
                    known_locations[keys[0]] = _get_between_location(
                        ins, known_locations
                    )
                elif keys[0] in known_locations and keys[1] in known_locations:
                    known_locations[keys[2]] = _get_reverse_between_location(
                        keys[2], ins, known_locations
                    )
                elif keys[0] in known_locations and keys[2] in known_locations:
                    known_locations[keys[1]] = _get_reverse_between_location(
                        keys[1], ins, known_locations
                    )
        if any(_key in known_locations for _key in ins_keys):
            if "is at" in instruction:
                return known_locations[ins_keys[0]]
            if "+" in instruction or "-" in instruction:
                return _get_additive_location(
                    instruction, known_locations[ins_keys[-1]]
                )
            if "between" in instruction:
                if ins_keys[1] in known_locations and ins_keys[2] in known_locations:
                    return _get_between_location(instruction, known_locations)
                elif ins_keys[0] in known_locations and ins_keys[1] in known_locations:
                    return _get_reverse_between_location(
                        ins_keys[2], ins, known_locations
                    )
        print(len(known_locations))


def _get_reverse_between_location(
    key: str, instruction: str, locations: dict[str, tuple[int, int]]
) -> tuple[int, int]:
    splited_ins = instruction.split()
    keys = [splited_ins[0], splited_ins[-3], splited_ins[-1]]
    first_cords = locations[keys[0]]
    if key == keys[2]:
        second_codrs = locations[keys[1]]
        return (
            int(2 * first_cords[0] - second_codrs[0]),
            int(2 * first_cords[1] - second_codrs[1]),
        )
    else:
        second_codrs = locations[keys[2]]
        return (
            int(-second_codrs[0] + 2 * first_cords[0]),
            int(-second_codrs[1] + 2 * first_cords[1]),
        )


def _get_at_location(instruction: str) -> tuple[int, int]:
    cords = instruction.split()[-1].split(",")
    return int(cords[0]), int(cords[1])


def _get_between_location(
    instruction: str, locations: dict[str, tuple[int, int]]
) -> tuple[int, int]:
    splited_ins = instruction.split()
    first_cords = locations[splited_ins[-3]]
    second_cords = locations[splited_ins[-1]]
    return (
        int(first_cords[0] - (first_cords[0] - second_cords[0]) / 2),
        int(first_cords[1] - (first_cords[1] - second_cords[1]) / 2),
    )


def _get_additive_location(
    instruction: str, from_cords: tuple[int, int], reverse: bool = False
) -> tuple[int, int]:
    splited_ins = instruction.split()
    additives = splited_ins[2].split(",")

    operation = _get_additive_operator(additives[0], reverse)
    x = operation(from_cords[0], int(additives[0][1:]))

    operation = _get_additive_operator(additives[1], reverse)
    y = operation(from_cords[1], int(additives[1][1:]))
    return x, y


def _get_additive_operator(additive: str, reverse: bool):
    if reverse:
        return operator.add if not "+" in additive else operator.sub
    return operator.add if "+" in additive else operator.sub


def _filter_instructions(
    instructions: list[str],
    instruction: str,
    filtered: set[str] | None = None,
    already_filtered: set[str] | None = None,
) -> set[str]:
    if not filtered:
        filtered = set()
    if not already_filtered:
        already_filtered = set()
    already_filtered.add(instruction)
    for key in _get_keys(instruction):
        pattern = re.compile(rf"\b{key}\b")
        matches = [text for text in instructions if pattern.search(text)]
        filtered.update(matches)
    for idx, ins in enumerate(instructions):
        if ins in filtered:
            del instructions[idx]
    for ins in [f for f in filtered if f not in already_filtered]:
        filtered.update(
            _filter_instructions(instructions, ins, filtered, already_filtered)
        )
    return filtered


def _get_keys(instruction: str) -> list[str]:
    splited_ins = instruction.split()
    keys = [splited_ins[0]]
    if "between" in splited_ins:
        keys.append(splited_ins[3])
    keys.append(splited_ins[-1])
    return keys


def _get_instruction(key: str, instructions: list[str]) -> str:
    for instruction in instructions:
        if instruction.startswith(f"{key} is "):
            return instruction
    for instruction in instructions:
        if f" {key}" in instruction:
            return instruction
    raise ValueError


def part_1() -> tuple[int, int]:
    return get_location("SHOVEL", INPUT)


def part_2() -> tuple[int, int]:
    return get_location("X", INPUT)


if __name__ in "__main__":
    print(part_1())
    print(part_2())
