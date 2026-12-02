#!/usr/bin/env python
import os
import sys
from pathlib import Path

from days import DAYS


def main():
    day = int(sys.argv[1])
    if day < 1 or day > 12:
        print(f"Day {day} is out of range")
        return

    path = (
        Path("res/example.txt")
        if len(sys.argv) > 2 and sys.argv[2][0] == "p"
        else data_path(day)
    )

    if not os.path.isdir("res/"):
        os.mkdir("res/")

    if not path.is_file():
        data = get_aoc_data(day)
        if data is None:
            print("Failed to retrieve puzzle data")
            return
        path.write_text(data)
    else:
        data = path.read_text()

    print(f"---------------<< Day {day} >>---------------")
    part1, part2 = run_day(day, data)
    if not part1 and not part2:
        print("Day is unimplemented")
    if part1 is not None:
        print("Part 1:", part1)
    if part2 is not None:
        print("Part 2:", part2)


def data_path(day: int) -> Path:
    return Path(f"res/day{day:02}.txt")


def get_aoc_data(day: int) -> str | None:
    import requests

    with open("../.aoc-cookie") as f:
        cookie = f.read().strip()

    response = requests.get(
        f"https://adventofcode.com/2026/day/{day}/input",
        headers={"cookie": f"session={cookie}", "Content-Type": "text/plain"},
    )
    if not response.ok:
        return None

    return response.content.decode()


def run_day(day: int, data: str) -> tuple[str | None, str | None]:
    res = DAYS[day - 1](data)
    if isinstance(res, tuple):
        return res
    else:
        return (res, None)


if __name__ == "__main__":
    main()
