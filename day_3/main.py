from pathlib import Path

if __name__ in "__main__":
    map = [
        list(row) for row in (Path(__file__).parent / "input").read_text().splitlines()
    ]
    print(len(map))
