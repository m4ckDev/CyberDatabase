import argparse

from cyberdb.doctor import run_doctor
from cyberdb.catalog import show_learning, show_tools, show_labs
from cyberdb.search import search_documents
from cyberdb.integrity import hash_file
from cyberdb.baseline import create_baseline, check_baseline
from cyberdb.audit import run_audit
from cyberdb.soc import analyze_logs
from cyberdb.dashboard import run_dashboard

VERSION = "0.3.0"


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
    commands.add_parser("audit", help="Audit local security settings")
    commands.add_parser("dashboard", help="Open interactive dashboard")

    search_parser = commands.add_parser(
        "search", help="Search knowledge base"
    )
    search_parser.add_argument("query", help="Keyword or phrase")

    hash_parser = commands.add_parser(
        "hash", help="Calculate and verify file hashes"
    )
    hash_parser.add_argument("filename", help="File to hash")
    hash_parser.add_argument(
        "--algorithm",
        choices=["sha256", "sha512"],
        default="sha256",
    )
    hash_parser.add_argument("--verify", help="Expected hash value")

    baseline_parser = commands.add_parser(
        "baseline", help="Directory integrity monitoring"
    )

    baseline_commands = baseline_parser.add_subparsers(
        dest="baseline_action", required=True
    )

    create_parser = baseline_commands.add_parser(
        "create", help="Create integrity baseline"
    )
    create_parser.add_argument("directory")
    create_parser.add_argument("--output", required=True)

    check_parser = baseline_commands.add_parser(
        "check", help="Check directory integrity"
    )
    check_parser.add_argument("directory")
    check_parser.add_argument("--file", required=True)
    check_parser.add_argument(
        "--report", help="Export results to a JSON report"
    )

    logs_parser = commands.add_parser(
        "logs", help="Analyze exported security logs"
    )
    logs_parser.add_argument("filename", help="JSON log file")
    logs_parser.add_argument(
        "--source",
        choices=["windows", "wazuh"],
        default="windows",
    )
    logs_parser.add_argument(
        "--report", help="Export analysis to a JSON report"
    )

    args = parser.parse_args()

    try:
        if args.command == "version":
            print(f"CyberDB v{VERSION}")
        elif args.command == "doctor":
            run_doctor()
        elif args.command == "dashboard":
            return run_dashboard()
        elif args.command == "audit":
            return run_audit()
        elif args.command == "learn":
            show_learning()
        elif args.command == "search":
            search_documents(args.query)
        elif args.command == "tools":
            show_tools()
        elif args.command == "labs":
            show_labs()
        elif args.command == "hash":
            return hash_file(
                args.filename, args.algorithm, args.verify
            )
        elif args.command == "baseline":
            if args.baseline_action == "create":
                return create_baseline(
                    args.directory, args.output
                )
            elif args.baseline_action == "check":
                return check_baseline(
                    args.directory, args.file, args.report
                )
        elif args.command == "logs":
            return analyze_logs(
                args.filename, args.source, args.report
            )
        else:
            parser.print_help()

    except (OSError, ValueError, KeyError) as error:
        parser.exit(1, f"Error: {error}\n")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())