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
    if "+" in ins or "-" in ins:
        splited_ins = ins.split()
        from_cords = get_location(splited_ins[-1], instructions)
        going = splited_ins[0].split(",")
        if "-" in going[0]:
            x = from_cords[0] - int(going[0][1:])
        else:
            x = from_cords[0] + int(going[0][1:])
        if "-" in going[1]:
            y = from_cords[1] - int(going[1][1:])
        else:
            y = from_cords[1] + int(going[1][1:])
        return x, y
    if "between" in ins:
        splited_ins = ins[len("between ") :].split(" and ")
        first_cords = get_location(splited_ins[0], instructions)
        second_cords = get_location(splited_ins[1], instructions)
        x = int(first_cords[0] - (first_cords[0] - second_cords[0]) / 2)
        y = int(first_cords[1] - (first_cords[1] - second_cords[1]) / 2)
        return x, y

    return 0, 0


def part_1() -> tuple[int, int]:
    return get_location("SHOVEL", prepare_input(INPUT))


if __name__ in "__main__":
    print(part_1())
    # print(part_2())
