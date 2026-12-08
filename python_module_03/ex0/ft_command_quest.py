import sys


def main() -> None:
    print("=== Command Quest ===")
    print(f"Program name: {sys.argv[0]}")

    total = len(sys.argv)
    if total == 1:
        print("No arguments provided!")
    else:
        print(f"Arguments received: {total - 1}")
        position = 1
        for argument in sys.argv[1:]:
            print(f"Arguments {position}: {argument}")
            position += 1

    print(f"Total arguments: {total}")


if __name__ == "__main__":
    main()
