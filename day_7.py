from utils import get_input

INPUT = get_input(day=7).splitlines()


def prepare_input(input: list[str]):
    return {
        instruction.split(" is ")[0]: instruction.split(" is ")[1]
        for instruction in input
    }


def get_location(key: str, instructions: dict[str, str]) -> tuple[int, int]:
    ins = instructions[key]
    if "at" in ins:
        cords = ins.split()[-1].split(",")
        return int(cords[0]), int(cords[1])
    return 0, 0


# def part_1() -> tuple[int,int]: ...

if __name__ in "__main__":
    # print(part_1())
    # print(part_2())
    ...
