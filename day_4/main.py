from pathlib import Path


def get_total_required_instructions(barcodes: list[str]) -> int:
    instructions = 0
    for code in barcodes:
        instructions += _get_total_instructions(code)
    return instructions


def _get_total_instructions(barcode: str) -> int:
    if not (possible_instructions := _get_possible_instructions(barcode)):
        return 1

    instructions = ""
    for symbol in barcode:
        if symbol != "?":
            instructions += symbol
            if _is_sequence_correct(instructions, list(barcode)):
                return len(instructions)
        else:
            for instruction in possible_instructions:
                if _is_sequence_correct(instructions + instruction, list(barcode)):
                    return len(instructions + instruction)
            instructions += instruction
    return 0


def _is_sequence_correct(instructions: str, barcode: list[str]) -> bool:
    while barcode:
        for instruction in instructions:
            if not barcode or barcode.pop(0) in [instruction, "?"]:
                continue
            else:
                return False
    return True


def _get_possible_instructions(barcode: str) -> list[str]:
    instructions = []
    for symbol in barcode:
        if symbol not in instructions and symbol != "?":
            instructions.append(symbol)
    return instructions


if __name__ in "__main__":
    barcodes = (Path(__file__).parent / "input").read_text().splitlines()

    total = get_total_required_instructions(barcodes)
    print(total)
