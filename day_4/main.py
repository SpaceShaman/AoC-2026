from pathlib import Path


def get_total_required_instructions(barcodes: list[list[str]]) -> int:
    return sum([get_fewest_number_of_instructions(barcode) for barcode in barcodes])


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
    barcodes = [
        list(c) for c in (Path(__file__).parent / "input").read_text().splitlines()
    ]

    part_1 = get_total_required_instructions(barcodes)
    print(part_1)

    barcode = list((Path(__file__).parent / "input").read_text().replace("\n", ""))

    part_2 = get_fewest_number_of_instructions(barcode)
    print(part_2)
