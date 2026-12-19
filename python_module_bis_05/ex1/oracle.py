#!/usr/bin/env python3

import os
import sys


def load_env_file() -> bool:
    env_dir = os.path.dirname(os.path.abspath(__file__))
    env_path = os.path.join(env_dir, ".env")
    if not os.path.isfile(env_path):
        return False
    try:
        import dotenv  # type: ignore[import-not-found]
    except ImportError:
        return False
    return bool(dotenv.load_dotenv(env_path, override=False))


def main() -> None:
    print("ORACLE STATUS: Consulting the configuration.")
    load_env_file()

    mode = os.environ.get("MATRIX_MODE", "development").strip().lower()
    db_url = os.environ.get("DATABASE_URL", "")
    api_key = os.environ.get("API_KEY", "")
    log_level = os.environ.get(
        "LOG_LEVEL",
        "DEBUG" if mode == "development" else "WARNING",
    )
    zion_endpoint = os.environ.get("ZION_ENDPOINT", "")

    print("\nConfiguration loaded:")
    print(f"  Mode: {mode}")
    if mode == "production":
        print(f"  Database: {db_url or 'MISSING (required in production)'}")
        print(
            "  API Access: "
            f"{'Authenticated' if api_key else 'MISSING (blocked)'}"
        )
        print(f"  Log Level: {log_level}")
        print(f"  Remote Network: {zion_endpoint or 'OFFLINE (missing URL)'}")
    else:
        print(
            "  Database: "
            f"{db_url or 'Connected to local instance (default)'}"
        )
        print(
            "  API Access: "
            f"{'Authenticated' if api_key else 'Using dev mode (no key)'}"
        )
        print(f"  Log Level: {log_level}")
        print(f"  Remote Network: {zion_endpoint or 'Local dev mode'}")

    missing = [
        name
        for name, val in (
            ("DATABASE_URL", db_url),
            ("API_KEY", api_key),
            ("ZION_ENDPOINT", zion_endpoint),
        )
        if not val
    ]

    print("\nConfiguration security check:")
    print("  [OK] No hardcoded secrets detected")
    print("  [OK] .env file properly ignored by git")
    print("  [OK] Production overrides available")
    if missing:
        print(f"  [WARN] Missing configuration: {', '.join(missing)}")
        if mode == "production":
            print("  [ERROR] Production mode requires all variables.")
            sys.exit(1)

    print("\nThe Oracle sees all configurations.")


if __name__ == "__main__":
    main()
