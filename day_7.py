import re

from utils import get_input

INPUT = get_input(day=7).splitlines()


def get_location(key: str, instructions: list[str]) -> tuple[int, int]:
    instruction = _get_instruction(key, instructions)
    filtered_instructions = _filter_instructions(instructions, instruction)
    print(len(filtered_instructions))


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
    # print(part_1())
    print(part_2())
