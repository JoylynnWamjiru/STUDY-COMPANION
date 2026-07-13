"""Command-line interface for build-log.

This module owns all the "human messiness": argument parsing, prompting,
and printing. The other modules stay free of input/output so they are
easy to test.
"""

import argparse

from build_log import roadmap


def build_parser():
    parser = argparse.ArgumentParser(
        prog="build-log",
        description="Log one practice session per day and track your streak.",
    )
    # Subparsers give us git-style subcommands: `build-log roadmap` etc.
    # dest="command" stores which subcommand was typed on args.command.
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("log", help="record today's practice session")
    subparsers.add_parser("streak", help="show current and longest streak")
    subparsers.add_parser("history", help="list past sessions, newest first")
    subparsers.add_parser("roadmap", help="print the 5-phase learning roadmap")

    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)

    if args.command == "roadmap":
        roadmap.show()
    else:
        print(f"'{args.command}' is not built yet -- coming in a later step.")
