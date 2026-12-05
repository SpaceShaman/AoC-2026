from collections.abc import Generator
from itertools import product
from pathlib import Path


def get_total_required_instructions(barcodes: list[str]) -> int:
    instructions = 0
    for code in barcodes:
        instructions += get_fewest_number_of_instructions(code)
    return instructions


def get_fewest_number_of_instructions(barcode: str) -> int:
    for seq in _iterate_potential_sequence(barcode):
        if _is_correct(seq, barcode):
            return len(seq)
    raise ValueError("No valid sequence found")


def get_fewest_number_of_instructions_in_long_code(barcode: str) -> int:
    for id in range(1, len(barcode) + 1):
        if _is_correct_in_long_code(barcode[:id], barcode):
            return len(barcode[:id])
    return 0


def _is_correct_in_long_code(sequence: str, barcode: str) -> bool:
    code = list(barcode)
    while code:
        for instruction in sequence:
            if not code:
                break
            c = code.pop(0)
            if instruction == "?":
                continue
            if c in [instruction, "?"]:
                continue
            return False
    return True


def _iterate_potential_sequence(barcode: str) -> Generator[str]:
    possible_instructions = _get_possible_instructions(barcode)
    unkonowns = 0
    for id, symbol in enumerate(barcode):
        if symbol == "?":
            unkonowns += 1
        for prod in product(possible_instructions, repeat=unkonowns):
            yield barcode[: id + 1].replace("?", "{}").format(*prod)


def _get_possible_instructions(barcode: str) -> str:
    return "".join(set(barcode.replace("?", ""))) or "x"


def _is_correct(sequence: str, barcode: str) -> bool:
    code = list(barcode)
    while code:
        for instruction in sequence:
            if not code or code.pop(0) in [instruction, "?"]:
                continue
            return False
    return True


if __name__ in "__main__":
    barcodes = (Path(__file__).parent / "input").read_text().splitlines()

    total = get_total_required_instructions(barcodes)
    print(total)

    barcode = "rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r"
    # barcode = (Path(__file__).parent / "input").read_text().replace("\n", "")

    fewest = get_fewest_number_of_instructions_in_long_code(barcode)
    print(fewest)
