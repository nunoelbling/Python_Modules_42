#!/usr/bin/env python3

import os
import site
import sys


def is_virtual_env() -> bool:
    """Return True if running inside a Python virtual environment."""
    return (
        hasattr(sys, "base_prefix")
        and sys.base_prefix != sys.prefix
    ) or hasattr(sys, "real_prefix")


def get_env_name() -> str:
    """Return the active virtual environment name or 'None detected'."""
    if not is_virtual_env():
        return "None detected"
    virtual_env = os.environ.get("VIRTUAL_ENV")
    if virtual_env:
        return os.path.basename(virtual_env.rstrip("/\\"))
    return os.path.basename(sys.prefix.rstrip("/\\"))


def get_reagent_path() -> str:
    """Return the preferred site-packages path for installing reagents."""
    site_packages = site.getsitepackages()
    for path in site_packages:
        if "site-packages" in path:
            return path
    if site_packages:
        return site_packages[0]
    return "Unavailable"


def main() -> None:
    """Display current Python environment isolation details."""
    if is_virtual_env():
        print("LABORATORY STATUS: The laboratory is sealed")
        print(f"Current Python: {sys.executable}")
        print(f"Virtual Environment: {get_env_name()}")
        print(f"Environment Path: {sys.prefix}")
        print("\nSUCCESS: You are working in an isolated environment!")
        print("Safe to install reagents without affecting")
        print("the global system.")
        print("\nReagent installation path:")
        print(get_reagent_path())
    else:
        print("LABORATORY STATUS: You are working in the open")
        print(f"Current Python: {sys.executable}")
        print(f"Virtual Environment: {get_env_name()}")
        print("\nWARNING: You are in the global environment!")
        print("Every reagent you install here leaks into the whole system.")
        print("\nTo seal the laboratory, run:")
        print("python3 -m venv lab_env")
        print("source lab_env/bin/activate # On Unix")
        print(r"lab_env\Scripts\activate # On Windows")
        print("\nThen run this program again.")


if __name__ == "__main__":
    main()
