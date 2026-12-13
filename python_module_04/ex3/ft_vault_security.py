#!/usr/bin/env python3


def secure_archive(
    filename: str,
    action: int | str = "read",
    content: str = "",
) -> tuple[bool, str]:
    """Safely reads or writes a file using a with context manager."""
    is_write = action in ("write", "w", 1)
    is_read = action in ("read", "r", 0)

    if not is_read and not is_write:
        return (False, f"Invalid action '{action}': expected read or write")

    try:
        if is_write:
            with open(filename, "w") as handle:
                handle.write(content)
            return (True, "Content successfully written to file")

        with open(filename, "r", encoding="utf-8") as handle:
            data = handle.read()
        return (True, data)
    except OSError as err:
        return (False, str(err))


def main() -> None:
    """Demonstrates secure_archive() across read and write scenarios."""
    print("=== Cyber Archives Security ===")

    print("Using 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file", "read"))

    print("Using 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("/etc/master.passwd", "read"))

    print("Using 'secure_archive' to read from a regular file:")
    ok, result = secure_archive("ancient_fragment.txt", "read")
    print((ok, result))

    print("Using 'secure_archive' to write previous content to a new file:")
    if ok:
        print(secure_archive("vault_backup.txt", "write", result))
    else:
        print(secure_archive("vault_backup.txt", "write", ""))


if __name__ == "__main__":
    main()
