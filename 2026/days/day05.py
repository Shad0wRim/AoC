def day05(data: str):
    instructions = data.split()

    reachable_nums = {"0"}
    reachable_nums = perform_all_ops(reachable_nums, instructions)
    reachable_nums = perform_all_ops(reachable_nums, instructions)
    reachable_nums = perform_all_ops(reachable_nums, instructions)
    part1 = sum(map(int, reachable_nums))

    reachable_nums = {"0"}
    while True:
        new_reachable_nums = {
            num
            for num in perform_all_ops(reachable_nums, instructions)
            if len(num) <= 4
        }
        if not reachable_nums.symmetric_difference(new_reachable_nums):
            break
        reachable_nums = new_reachable_nums
    part2 = sum(map(int, reachable_nums))

    return part1, part2


def perform_all_ops(nums: set[str], instrs: list[str]) -> set[str]:
    new_nums = set()
    for instr in instrs:
        for num in nums:
            new_nums.add(perform_oper(num, instr))
    return nums.union(new_nums)


def perform_oper(num: str, instr: str) -> str:
    match [c for c in instr]:
        case ["[", digit, "]"]:
            return str(int(num + digit))
        case ["[", "*", digit, "]"]:
            return str(int(num) * int(digit))
        case ["[", "/", digit, "]"]:
            return str(int(num) // int(digit))
        case ["[", digit1, "-", ">", digit2, "]"]:
            return num.replace(digit1, digit2)
        case ["[", "o", "c", "t", "]"]:
            return oct(int(num))[2:]
        case ["[", "b", "k", "s", "p", "]"]:
            return num[:-1] or "0"
        case _:
            raise ValueError
    return num
