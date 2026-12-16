#!/usr/bin/env python3

import os
import sys


def load_dotenv_if_available(env_path: str = ".env") -> bool:
    """Load variables from .env if python-dotenv
    is installed and file exists."""
    if not os.path.isfile(env_path):
        return False
    try:
        import dotenv  # type: ignore[import-not-found]
    except ImportError:
        return False
    return bool(dotenv.load_dotenv(env_path))


def validate_config(config: dict[str, str]) -> list[str]:
    """Return a list of configuration warnings or missing/weak entries."""
    warnings: list[str] = []

    mode = config["MATRIX_MODE"].strip().lower()
    if mode not in ("development", "production"):
        warnings.append(
            f"Unknown MATRIX_MODE '{config['MATRIX_MODE']}' "
            "(expected 'development' or 'production')"
        )

    api_key = config["API_KEY"].strip()
    if not api_key:
        warnings.append("API_KEY is missing or empty")
    elif api_key in ("change_me_dev_key", "secret", "changeme", "default"):
        warnings.append("API_KEY is using a placeholder/default value")

    db_url = config["DATABASE_URL"].strip()
    if not db_url:
        warnings.append("DATABASE_URL is missing or empty")

    port_raw = config["ZION_PORT"].strip()
    if not port_raw.isdigit() or not (1 <= int(port_raw) <= 65535):
        warnings.append(
            f"ZION_PORT '{port_raw}' is not a valid port (1-65535)"
        )

    return warnings


def read_config() -> dict[str, str]:
    """Read configuration from environment
    variables (after optional .env load)."""
    return {
        "MATRIX_MODE": os.environ.get("MATRIX_MODE", "development"),
        "DATABASE_URL": os.environ.get("DATABASE_URL", ""),
        "API_KEY": os.environ.get("API_KEY", ""),
        "LOG_LEVEL": os.environ.get("LOG_LEVEL", "INFO"),
        "ZION_PORT": os.environ.get("ZION_PORT", "8000"),
    }


def main() -> None:
    """Display loaded configuration and check environment safety."""
    print("ORACLE STATUS: Reading configuration...\n")
    dotenv_loaded = load_dotenv_if_available(".env")
    if dotenv_loaded:
        print("Loaded variables from .env")
    else:
        print("Using process environment (no .env loaded)")

    config = read_config()
    print(f"Mode:     {config['MATRIX_MODE']}")
    print(f"Database: {config['DATABASE_URL'] or '<not set>'}")
    print(f"API Key:  {'<configured>' if config['API_KEY'] else '<missing>'}")
    print(f"Log Level:{config['LOG_LEVEL']}")
    print(f"Port:     {config['ZION_PORT']}")

    warnings = validate_config(config)
    print("\nEnvironment security check:")
    if not warnings:
        print("  [OK] Configuration looks valid and ready.")
    else:
        for item in warnings:
            print(f"  [WARN] {item}")
        sys.exit(1)


if __name__ == "__main__":
    main()
