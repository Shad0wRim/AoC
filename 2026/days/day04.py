from collections.abc import Iterator


def day04(data: str):
    barcodes = data.splitlines()
    part1 = 0
    for barcode in barcodes:
        part1 += len(generate_instructions(barcode))

    barcode = "".join(barcodes)
    part2 = len(generate_instructions(barcode))

    return part1, part2


def generate_instructions(barcode: str) -> list[str]:
    code_list = [c for c in barcode]
    for window_size in range(1, len(barcode) + 1):
        pattern_found = True
        instructions = ["?"] * window_size

        for barcode_window in windows(code_list, window_size):
            if not windows_match(barcode_window, instructions):
                pattern_found = False
                break
        if pattern_found:
            break

    return instructions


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
