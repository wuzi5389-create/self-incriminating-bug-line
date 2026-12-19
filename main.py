#!/usr/bin/env python3
"""One self-incriminating bug report line.

Writes the line to /output/entry.txt when graded, ./entry.txt locally.
"""
import os

LINE = (
    "App exposes my password every time I paste it into "
    "the public bug report I filed about it."
)


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    assert 1 <= len(LINE) <= 200, "line must fit the 200 character cap"
    path = output_path()
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
