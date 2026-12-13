#!/usr/bin/env python3

import sys
from typing import IO


def write_err(message: str) -> None:
    """Writes a prefixed error message to standard error."""
    sys.stderr.write(f"[STDERR] {message}\n")
    sys.stderr.flush()


def read_archive(filename: str) -> str | None:
    """Reads an existing archive file, sending errors to stderr."""
    sys.stdout.write(f"Accessing file '{filename}'\n")
    file: IO[str] | None = None
    try:
        file = open(filename, "r")
        content = file.read()
        file.close()
        sys.stdout.write(
            content + ("" if content.endswith("\n") or not content else "\n")
        )
        sys.stdout.write(f"File '{filename}' closed.\n")
        return content
    except OSError as err:
        if file is not None:
            try:
                file.close()
            except OSError:
                pass
        write_err(f"Error opening file '{filename}': {err}")
        return None


def transform_content(content: str) -> str:
    """Appends '#' to the end of each line while preserving newlines."""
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


def prompt_target_filename() -> str:
    """Reads a line from sys.stdin without using input()."""
    sys.stdout.write("Enter new file name (or empty): ")
    sys.stdout.flush()
    line = sys.stdin.readline()
    if not line:
        return ""
    return line.rstrip("\r\n").strip()


def save_archive(target_name: str, data: str) -> None:
    """Saves transformed content to target_name, reporting errors on stderr."""
    sys.stdout.write(f"Saving data to '{target_name}'\n")
    file: IO[str] | None = None
    try:
        file = open(target_name, "w", encoding="utf-8")
        file.write(data)
        file.close()
        sys.stdout.write(f"Data saved in file '{target_name}'.\n")
    except OSError as err:
        if file is not None:
            try:
                file.close()
            except OSError:
                pass
        write_err(f"Error saving file '{target_name}': {err}")
        sys.stdout.write("Data not saved.\n")


def main() -> None:
    """Manages standard streams for reading, transforming, and saving."""
    if len(sys.argv) != 2:
        write_err("Usage: ft_stream_management.py <file>")
        return

    sys.stdout.write("=== Cyber Archives Recovery & Preservation ===\n")
    original = read_archive(sys.argv[1])
    if original is None:
        return

    transformed = transform_content(original)
    sys.stdout.write("Transform data:\n")
    sys.stdout.write(
        transformed
        + ("" if transformed.endswith("\n") or not transformed else "\n")
    )

    target_name = prompt_target_filename()
    if not target_name:
        sys.stdout.write("Not saving data.\n")
        return

    save_archive(target_name, transformed)


if __name__ == "__main__":
    main()
