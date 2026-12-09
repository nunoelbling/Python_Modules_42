import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        text = input("Enter new coordinates as floats in format 'x,y,z':")
        try:
            x, y, z = text.split(",")
        except ValueError:
            print("Invalid syntax")
            continue

        values: list[float] = []
        for part in (x, y, z):
            part = part.strip()
            try:
                values += [float(part)]
            except ValueError as error:
                message, = error.args
                print(f"Error on parameter '{part}': {message}")
                break

        else:
            return (values[0], values[1], values[2])


def get_distance(start: tuple[float, float, float],
                 end: tuple[float, float, float]) -> float:
    x1, y1, z1 = start
    x2, y2, z2 = end
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2 + (z2 - z1)**2)


def main() -> None:
    print("=== Game Coordinate System ===")
    print("\nGet a first set of coordinates")
    first = get_player_pos()
    print(f"Got a first tuple: {first}")
    print(f"It includes: X={first[0]}, Y={first[1]}, Z={first[2]}")
    center = (0.0, 0.0, 0.0)
    print(f"Distance to center: {round(get_distance(center, first), 4)}")
    print("\nGet a second set of coordinates")
    second = get_player_pos()
    print("Distance between the 2 sets of coordinates: "
          f"{round(get_distance(first, second), 4)}")


if __name__ == "__main__":
    main()
