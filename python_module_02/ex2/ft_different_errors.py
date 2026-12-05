#!/usr/bin/env python3
def garden_operations(operation_number: int) -> None:
    """Triggers a specific built-in error based on operation_number."""
    if operation_number == 0:
        int("abc")
    elif operation_number == 1:
        _ = 10 / 0
    elif operation_number == 2:
        open("/non/existent/file")
    elif operation_number == 3:
        _ = "plant_" + 5

    else:
        return


def test_error_types() -> None:
    """Demonstrates catching individual and multiple exception types."""
    print("Garden Error Types Demo ===")

    for op in range(5):
        print(f"Testing operation {op}...")
        try:
            garden_operations(op)
            print("Operation completed successfully")
        except ValueError as e:
            print(f"Caught ValueError: {e}")
        except ZeroDivisionError as e:
            print(f"Caught ZeroDivisionError: {e}")
        except FileNotFoundError as e:
            print(f"Caught FileNotFoundError: {e}")
        except TypeError as e:
            print(f"Caught TypeError: {e}")

    print("\nTesting multiple errors in a single try/except...")
    for sample_op in [0, 1]:
        try:
            garden_operations(sample_op)
        except (ValueError, ZeroDivisionError) as e:
            print(f"Caught grouped error: {e}")

    print("All error types tested successfully!")


if __name__ == "__main__":
    test_error_types()
