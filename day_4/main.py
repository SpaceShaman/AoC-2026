from pathlib import Path


def get_total_required_instructions(barcodes: list[str]) -> int:
    instructions = 0
    for code in barcodes:
        instructions += _get_total_instructions(code)
    return instructions


def _get_total_instructions(barcode: str) -> int:
    instructions = ""
    for symbol in barcode:
        instructions += symbol
        if _is_sequence_correct(instructions, list(barcode)):
            return len(instructions)
    return 0


def _is_sequence_correct(instructions: str, barcode: list[str]) -> bool:
    while barcode:
        for instruction in instructions:
            if not barcode or barcode.pop(0) == instruction:
                continue
            else:
                return False
    return True


if __name__ in "__main__":
    barcodes = (Path(__file__).parent / "input").read_text().splitlines()

    total = _get_total_instructions("rgbrgbrgbr")
    print(total)
