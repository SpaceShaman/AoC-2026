from pathlib import Path


def get_total_required_instructions(barcodes: list[str]) -> int:
    instructions = 0
    for code in barcodes:
        instructions += get_fewest_number_of_instructions(list(code))
    return instructions


def get_fewest_number_of_instructions(barcode: list[str]) -> int:
    sequence = []
    for symbol in barcode:
        sequence.append(symbol)
        chunk_size = len(sequence)
        chunks = [
            barcode[i : i + chunk_size] for i in range(0, len(barcode), chunk_size)
        ]

        seq_copy = sequence.copy()

        chunk_id = 0
        while True:
            if chunk_id == len(chunks):
                return len(sequence)
            chunk = chunks[chunk_id]
            chunk_id += 1
            for symbol_id, chunk_symbol in enumerate(chunk):
                if seq_copy[symbol_id] == "?" and chunk_symbol != "?":
                    seq_copy[symbol_id] = chunk_symbol
                    chunk_id = 0
                if chunk_symbol not in [seq_copy[symbol_id], "?"]:
                    break
            else:
                continue
            break
    return 0


if __name__ in "__main__":
    barcodes = (Path(__file__).parent / "input").read_text().splitlines()

    total = get_total_required_instructions(barcodes)
    print(total)

    barcode = list((Path(__file__).parent / "input").read_text().replace("\n", ""))

    result = get_fewest_number_of_instructions(barcode)
    print(result)
