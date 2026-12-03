"""Command line entry point of the dummy app."""
import sys

from app.greet import greet
from app.version import VERSION


def main() -> None:
    """Print the version for --version, otherwise a greeting."""
    print(VERSION if "--version" in sys.argv[1:] else greet("World"))


if __name__ == "__main__":
    main()
