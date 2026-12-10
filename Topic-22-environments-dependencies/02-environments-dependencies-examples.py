"""Show which interpreter is running and whether an optional import is visible."""

import importlib.util
import sys


def main():
    print(f"Python version: {sys.version.split()[0]}")
    print(f"Executable: {sys.executable}")
    print(f"Environment prefix: {sys.prefix}")
    print(f"Base prefix: {sys.base_prefix}")
    print(f"Running in a venv: {sys.prefix != sys.base_prefix}")

    colorama = importlib.util.find_spec("colorama")
    if colorama is None:
        print("Colorama import: unavailable")
    else:
        print(f"Colorama import: {colorama.origin}")


if __name__ == "__main__":
    main()
