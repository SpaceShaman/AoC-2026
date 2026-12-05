from itertools import product
from pathlib import Path


def get_total_required_instructions(barcodes: list[str]) -> int:
    instructions = 0
    for code in barcodes:
        instructions += _get_total_instructions(code)
    return instructions


def _get_total_instructions(barcode: str) -> int:
    total = 99
    for code in _get_all_possible_codes(barcode):
        instructions = ""
        for symbol in code:
            instructions += symbol
            instructions_count = len(instructions)
            if (
                _is_sequence_correct(instructions, list(code))
                and instructions_count < total
            ):
                total = instructions_count
    return total


def _is_sequence_correct(instructions: str, barcode: list[str]) -> bool:
    while barcode:
        for instruction in instructions:
            if not barcode or barcode.pop(0) == instruction:
                continue
            else:
                return False
    return True


def _get_all_possible_codes(barcode: str) -> list[str]:
    possible_instructions = "".join(set(barcode.replace("?", "")))
    if not possible_instructions:
        return ["a"]
    prod = product(possible_instructions, repeat=barcode.count("?"))
    barcode = barcode.replace("?", "{}")
    return [barcode.format(*p) for p in prod]


if __name__ in "__main__":
    barcodes = (Path(__file__).parent / "input").read_text().splitlines()

    total = get_total_required_instructions(barcodes)
    print(total)
