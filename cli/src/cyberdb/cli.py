import argparse

from cyberdb.doctor import run_doctor
from cyberdb.catalog import show_learning, show_tools, show_labs
from cyberdb.search import search_documents

VERSION = "0.1.0"


def main():
    parser = argparse.ArgumentParser(
        prog="cyberdb",
        description="CyberDatabase Command-Line Interface",
    )

    parser.add_argument(
        "--version",
        action="version",
        version=f"CyberDB v{VERSION}",
    )

    commands = parser.add_subparsers(dest="command")

    commands.add_parser("version", help="Display version")
    commands.add_parser("tools", help="Browse tool catalog")
    commands.add_parser("labs", help="Browse training labs")
    commands.add_parser("learn", help="Browse learning paths")
    commands.add_parser("doctor", help="Check system dependencies")

    search_parser = commands.add_parser(
        "search", help="Search knowledge base"
    )
    search_parser.add_argument(
        "query", help="Keyword or phrase"
    )

    args = parser.parse_args()

    if args.command == "version":
        print(f"CyberDB v{VERSION}")
    elif args.command == "doctor":
        run_doctor()
    elif args.command == "learn":
        show_learning()
    elif args.command == "search":
        search_documents(args.query)
    elif args.command == "tools":
        show_tools()
    elif args.command == "labs":
        show_labs()
    else:
        parser.print_help()


if __name__ == "__main__":
    main()