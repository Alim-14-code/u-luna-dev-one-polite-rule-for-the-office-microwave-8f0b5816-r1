#!/usr/bin/env python3
"""Write one polite rule for the office microwave to /output/entry.txt."""

import os

ENTRY = (
    "Please, kind soul, cover your soup — the ceiling has already "
    "tasted enough of everyone's lunch."
)


def write_entry(text: str, out_dir: str) -> str:
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    return path


def verify_entry(text: str, path: str) -> str:
    with open(path, encoding="utf-8") as fh:
        content = fh.read()
    char_count = len(content.rstrip("\n"))
    line_count = content.count("\n")
    assert line_count == 1 and char_count == len(ENTRY), (char_count, line_count)
    summary = (
        f"char count (excl newline): {char_count}\n"
        f"line count: {line_count}\n"
        f"content: {content.rstrip()}"
    )
    assert content == text + "\n", "written content mismatch"
    return f"chars={char_count} lines={line_count}\n{content.rstrip()}"


def main() -> None:
    path = write_entry(ENTRY, "/output")
    print(verify_entry(ENTRY, path))


if __name__ == "__main__":
    main()
