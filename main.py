#!/usr/bin/env python3
"""Write one funny line to /output/entry.txt (or ./entry.txt locally)."""
import os

LINE = 'App exposes my password every time I paste it into the public bug report I filed about it.'


def main():
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
