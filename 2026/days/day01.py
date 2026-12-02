from collections import Counter
from math import prod


def day01(data: str):
    ids = [int(id) for id in data.splitlines()]
    counts = Counter(ids).most_common()
    part1 = prod(value for value, _ in counts[:3])
    part2 = prod(value for value, _ in counts[-3:])

    return part1, part2
