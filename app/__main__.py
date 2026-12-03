"""Command line entry point of the dummy app."""
import argparse

from app.greet import greet
from app.version import VERSION


def main() -> None:
    """Print the version for --version, otherwise greet --name."""
    parser = argparse.ArgumentParser(prog="app")
    parser.add_argument("--name", default="World", help="who to greet")
    parser.add_argument("--version", action="version", version=VERSION)
    parser_args = parser.parse_args()
    print(greet(parser_args.name))


if __name__ == "__main__":
    main()
