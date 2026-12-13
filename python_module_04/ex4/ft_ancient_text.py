#!/usr/bin/env python3

import sys
from typing import IO


def recover_file(filename: str) -> None:
    """Opens a file, reads its content like cat, and closes it."""
    print(f"Accessing file '{filename}'")
    file: IO[str] | None = None
    try:
        file = open(filename, "r", encoding="utf-8")
        content = file.read()
        print(
            content,
            end="" if content.endswith("\n") or not content else "\n",
        )
        file.close()
        print(f"File '{filename}' closed.")
    except OSError as err:
        if file is not None:
            try:
                file.close()
            except OSError:
                pass
        print(f"Error opening file '{filename}': {err}")


def main() -> None:
    """Entry point for ancient text recovery."""
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return

    print("=== Cyber Archives Recovery ===")
    recover_file(sys.argv[1])


if __name__ == "__main__":
    main()
