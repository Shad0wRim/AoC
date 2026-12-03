def day02(data: str):
    program = [
        {
            "r": 6,
            "o": 1,
            "y": 2,
            "g": 3,
            "b": 4,
            "v": 5,
        }[inst]
        for inst in data.strip()
    ]

    part1 = calc_dist(program)
    program.sort(reverse=True)
    part2 = calc_dist(program)

    return part1, part2


def calc_dist(program: list[int]) -> int:
    prev_inst = 6
    res = 0
    for inst in program:
        res += inst - prev_inst + 6 * (inst <= prev_inst)
        prev_inst = inst
    return res
