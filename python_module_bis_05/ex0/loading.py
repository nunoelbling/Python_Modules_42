#!/usr/bin/env python3

import importlib
import sys

REQUIRED_PACKAGES: dict[str, str] = {
    "pandas": "Data manipulation",
    "numpy": "Numerical computation",
}


def check_package(package_name: str) -> tuple[bool, str]:
    try:
        module = importlib.import_module(package_name)
    except ImportError:
        return (False, "not installed")
    version = getattr(module, "__version__", "unknown")
    return (True, str(version))


def main() -> None:
    print("REAGENT STATUS: Loading reagents...")
    print("Checking dependencies:")

    all_ready = True
    for pkg, role in REQUIRED_PACKAGES.items():
        available, version = check_package(pkg)
        if available:
            print(f"  [OK] {pkg} ({version}) - {role} ready")
        else:
            all_ready = False
            print(f"  [MISSING] {pkg} ({version}) - {role}")

    print("\npip vs Poetry:")
    print(
        "  requirements.txt declares what to install; "
        "pip resolves it at install time."
    )
    print(
        "  pyproject.toml declares the same constraints, and Poetry pins "
        "resolved versions in poetry.lock so every install is identical."
    )

    if not all_ready:
        print("\nInstall missing reagents:")
        print("  pip install -r ex0/requirements.txt")
        print("  poetry install && poetry run python ex0/loading.py")
        sys.exit(1)

    print("\nAll reagents present and accounted for.")


if __name__ == "__main__":
    main()
