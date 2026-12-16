#!/usr/bin/env python3

import importlib
import sys
from typing import Any

REQUIRED_PACKAGES: dict[str, str] = {
    "numpy": "Numerical computation",
    "pandas": "Data manipulation",
    "matplotlib": "Visualization",
}


def check_package(package_name: str) -> tuple[bool, str]:
    """Check if a package is importable and return (available, version)."""
    try:
        module = importlib.import_module(package_name)
    except ImportError:
        return (False, "not installed")
    version = getattr(module, "__version__", "unknown")
    return (True, str(version))


def check_all_dependencies() -> dict[str, tuple[bool, str, str]]:
    """Return status for all required reagents."""
    results: dict[str, tuple[bool, str, str]] = {}
    for pkg, role in REQUIRED_PACKAGES.items():
        available, version = check_package(pkg)
        results[pkg] = (available, version, role)
    return results


def print_missing_help() -> None:
    """Print instructions to install missing reagents via pip or Poetry."""
    print("\nMissing reagents detected!")
    print("Install with pip:")
    print("  pip install -r ex0/requirements.txt")
    print("Or install with Poetry:")
    print("  poetry install")


def run_matrix_analysis(np_mod: Any, pd_mod: Any, plt_mod: Any) -> None:
    """Generate a synthetic dataset,
    process it with pandas, and save a plot."""
    print("\nAnalyzing Matrix data...")
    print("Generating 1000 data points...")
    rng = np_mod.random.default_rng(42)
    values = rng.normal(loc=0.0, scale=1.0, size=1000)

    print("Processing with Pandas...")
    df = pd_mod.DataFrame({"signal": values})
    mean_val = float(df["signal"].mean())
    std_val = float(df["signal"].std())
    print(
        f"Processed {len(df)} entries (mean={mean_val:.3f}, std={std_val:.3f})"
    )

    output_file = "matrix_analysis.png"
    print(f"Generating visualization ({output_file})...")
    fig, ax = plt_mod.subplots(figsize=(6, 4))
    ax.plot(df.index, df["signal"], linewidth=0.8)
    ax.set_title("Matrix Signal Analysis")
    ax.set_xlabel("Sample")
    ax.set_ylabel("Value")
    fig.tight_layout()
    fig.savefig(output_file)
    plt_mod.close(fig)
    print(f"Analysis complete! Results saved to: {output_file}")


def main() -> None:
    """Verify required packages and run analysis when all are available."""
    print("LOADING STATUS: Loading programs...\n")
    print("Checking dependencies:")

    statuses = check_all_dependencies()
    all_ready = True
    for pkg, (available, version, role) in statuses.items():
        if available:
            print(f"  [OK] {pkg} ({version}) - {role} ready")
        else:
            all_ready = False
            print(f"  [MISSING] {pkg} ({version}) - {role}")

    if not all_ready:
        print_missing_help()
        sys.exit(1)

    np_mod = importlib.import_module("numpy")
    pd_mod = importlib.import_module("pandas")
    plt_mod = importlib.import_module("matplotlib.pyplot")
    run_matrix_analysis(np_mod, pd_mod, plt_mod)


if __name__ == "__main__":
    main()
