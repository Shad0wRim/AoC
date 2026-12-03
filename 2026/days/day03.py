def day03(data: str):
    forest = [[c == "#" for c in line] for line in data.strip().splitlines()]
    size = (len(forest), len(forest[0]))

    part1 = 0
    for i in range(size[0] - 1):
        for j in range(size[1] - 1):
            top_left = (i, j)
            if not index(forest, top_left):
                continue

            for square_side_len in range(1, min([size[0] - i, size[1] - j])):
                top_right = (i, j + square_side_len)
                bottom_left = (i + square_side_len, j)
                bottom_right = (i + square_side_len, j + square_side_len)

                if (
                    index(forest, top_right)
                    and index(forest, bottom_left)
                    and index(forest, bottom_right)
                ):
                    part1 += 1

    part2 = 0
    for i in range(size[0] - 1):
        for j in range(size[1] - 1):
            for square_side_len in range(1, min([size[0] - i, size[1] - j])):
                for offset in range(square_side_len):
                    top_left = (i, j + offset)
                    top_right = (i + offset, j + square_side_len)
                    bottom_left = (i + square_side_len - offset, j)
                    bottom_right = (i + square_side_len, j + square_side_len - offset)

                    if (
                        index(forest, top_left)
                        and index(forest, top_right)
                        and index(forest, bottom_left)
                        and index(forest, bottom_right)
                    ):
                        part2 += 1

    return part1, part2


def index(forest: list[list[bool]], coord: tuple[int, int]) -> bool:
    return forest[coord[0]][coord[1]]
