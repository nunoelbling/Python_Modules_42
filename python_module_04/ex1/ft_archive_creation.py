#!/usr/bin/env python3

import sys
from typing import IO


def read_archive(filename: str) -> str | None:
    """Reads an existing archive file and returns its content."""
    print(f"Accessing file '{filename}'")
    file: IO[str] | None = None
    try:
        file = open(filename, "r")
        content = file.read()
        file.close()
        print(
            content,
            end="" if content.endswith("\n") or not content else "\n",
            )
        print(f"File '{filename}' closed.")
        return content
    except OSError as err:
        if file is not None:
            try:
                file.close()
            except OSError:
                pass
        print(f"Error opening file '{filename}': {err}")
        return None


def transform_content(content: str) -> str:
    """Appends '#' at the end of each line while preserving newlines."""
    if not content:
        return ""
    lines = content.splitlines(keepends=True)
    transformed: list[str] = []
    for line in lines:
        if line.endswith("\n"):
            transformed.append(f"{line[:-1]}#\n")
        else:
            transformed.append(f"{line}#")
    return "".join(transformed)


def save_archive(target_name: str, data: str) -> None:
    """Creates or overwrites target_name with transformed archive data."""
    print(f"Saving data to '{target_name}'")
    file: IO[str] | None = None
    try:
        file = open(target_name, "w", encoding="utf-8")
        file.write(data)
        file.close()
        print(f"Data saved in file '{target_name}'.")
    except OSError as err:
        if file is not None:
            try:
                file.close()
            except OSError:
                pass
        print(f"Error saving file '{target_name}': {err}")


def main() -> None:
    """Reads an archive, transforms lines with '#', and optionally saves."""
    if len(sys.argv) != 2:
        print("Usage: ft_archive_creation.py <file>")
        return

    print("=== Cyber Archives Recovery & Preservation ===")
    original = read_archive(sys.argv[1])
    if original is None:
        return

    transformed = transform_content(original)
    print("Transform data:")
    print(
        transformed,
        end="" if transformed.endswith("\n") or not transformed else "\n",
        )

    target_name = input("Enter new file name (or empty): ").strip()
    if not target_name:
        print("Not saving data.")
        return

    save_archive(target_name, transformed)


if __name__ == "__main__":
    main()
