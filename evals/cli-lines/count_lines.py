import sys
from pathlib import Path


def count_lines(text):
    return len(text.splitlines())


if __name__ == "__main__":
    print(count_lines(Path(sys.argv[1]).read_text().strip()))
