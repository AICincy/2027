"""Show the active Python interpreter and environment."""

import argparse
import platform
import sys


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()

    environment = "virtual" if sys.prefix != sys.base_prefix else "base"
    print(f"Python {platform.python_version()} ({environment} environment)")
    print(sys.executable)


if __name__ == "__main__":
    main()
