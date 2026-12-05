from pathlib import Path


def get_total_required_instructions(barcodes: list[str]) -> int:
    instructions = 0
    for code in barcodes:
        instructions += _get_total_instructions(code)
    return instructions


def _get_total_instructions(barcode: str) -> int:
    return 0


if __name__ in "__main__":
    barcodes = (Path(__file__).parent / "input").read_text().splitlines()
