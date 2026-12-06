from collections.abc import Iterator


def day04(data: str):
    barcodes = data.splitlines()
    part1 = 0
    for code in barcodes:
        code = [c for c in code]
        for window_size in range(1, len(code) + 1):
            pattern_found = True
            instructions = ["?"] * window_size

            for barcode_window in windows(code, window_size):
                if not windows_match(barcode_window, instructions):
                    pattern_found = False
                    break

            if pattern_found:
                part1 += window_size
                break

    part2 = 0
    code = [c for c in data if c != "\n"]
    for window_size in range(1, len(code) + 1):
        pattern_found = True
        instructions = ["?"] * window_size

        for barcode_window in windows(code, window_size):
            if not windows_match(barcode_window, instructions):
                pattern_found = False
                break

        if pattern_found:
            part2 = window_size
            break

    return part1, part2


def windows(data: list[str], size: int) -> Iterator[list[str]]:
    index = 0
    while index < len(data):
        if index + size > len(data):
            yield data[index:]
        else:
            yield data[index : index + size]
        index += size


def windows_match(data: list[str], instructions: list[str]) -> bool:
    for i in range(min(len(data), len(instructions))):
        if data[i] != "?" and instructions[i] == "?":
            instructions[i] = data[i]

        if data[i] != instructions[i] and data[i] != "?" and instructions[i] != "?":
            return False
    return True
