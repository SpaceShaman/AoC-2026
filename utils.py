from pathlib import Path


def get_input(day: int) -> str:
    return (Path(__file__).parent / f"inputs/day_{day}").read_text()
