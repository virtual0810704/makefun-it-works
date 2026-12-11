"""It Works on My Machine: DEBUG=true since March, client clicked twice."""

import os

LINE = (
    "It works on my machine, where DEBUG=true has been set since March, "
    "the cache is warm, and no client has ever clicked Save twice at 9:04 a.m."
)


def emit(line):
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


def main():
    emit(LINE)


if __name__ == "__main__":
    main()
