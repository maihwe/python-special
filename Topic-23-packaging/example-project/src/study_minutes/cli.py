"""Command-line interface for totaling study sessions."""

import argparse

from . import total_minutes


def main():
    parser = argparse.ArgumentParser(description="Total study session durations.")
    parser.add_argument("minutes", nargs="+", type=int, help="session lengths in whole minutes")
    args = parser.parse_args()

    if any(duration < 0 for duration in args.minutes):
        parser.error("durations must be nonnegative")

    print(f"Total: {total_minutes(args.minutes)} minutes")
    return 0
