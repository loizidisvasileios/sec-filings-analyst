"""Command-line interface: filings-analyst <command>."""

import argparse

from filings_analyst.ingestion.download import ingest


def main() -> None:
    parser = argparse.ArgumentParser(prog="filings-analyst")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser(
        "ingest", help="download the filings listed in corpus/filings.csv"
    )
    args = parser.parse_args()

    if args.command == "ingest":
        ingest()
