import argparse
import json
import sqlite3

from cyberdb.doctor import run_doctor
from cyberdb.catalog import show_learning, show_tools, show_labs
from cyberdb.search import search_documents
from cyberdb.integrity import hash_file
from cyberdb.baseline import create_baseline, check_baseline
from cyberdb.audit import run_audit
from cyberdb.soc import analyze_logs
from cyberdb.dashboard import run_dashboard
from cyberdb.correlation import correlate_logs
from cyberdb.file_intel import scan_local_files
from cyberdb.feeds import refresh_malwarebazaar
from cyberdb.credentials import save_feed_key
from cyberdb.intel import (
    initialize_database,
    database_status,
    import_indicators_csv,
    add_indicator,
    find_indicator,
    list_indicators,
)

VERSION = "0.4.0"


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

    intel_parser = commands.add_parser(
        "intel", help="Local threat intelligence management"
    )
    intel_parser.add_argument(
        "--db", required=True, help="SQLite database path"
    )

    intel_commands = intel_parser.add_subparsers(
        dest="intel_action", required=True
    )

    intel_commands.add_parser("init", help="Initialize IOC database")
    intel_commands.add_parser("list", help="List stored indicators")

    scan_parser = intel_commands.add_parser(
        "scan-files", help="Match local file hashes against known indicators"
    )
    scan_parser.add_argument("target")
    scan_parser.add_argument(
        "--recursive", action="store_true",
        help="Include subdirectories"
    )
    scan_parser.add_argument(
        "--report", help="Export findings to JSON"
    )

    intel_commands.add_parser(
        "status", help="Display intelligence database status"
    )

    intel_commands.add_parser(
        "key-store", help="Store API key in Windows Credential Manager"
    )

    intel_commands.add_parser(
        "refresh", help="Refresh MalwareBazaar hash intelligence"
    )

    import_parser = intel_commands.add_parser(
        "import", help="Import indicators from CSV"
    )
    import_parser.add_argument("filename")

    correlate_parser = intel_commands.add_parser(
        "correlate", help="Correlate exported Wazuh alerts"
    )
    correlate_parser.add_argument("filename")
    correlate_parser.add_argument(
        "--report", help="Export correlation report to JSON"
    )

    add_parser = intel_commands.add_parser(
        "add", help="Add an indicator"
    )
    add_parser.add_argument(
        "kind", choices=["ip", "domain", "sha256"]
    )
    add_parser.add_argument("value")
    add_parser.add_argument("--source", required=True)

    lookup_parser = intel_commands.add_parser(
        "lookup", help="Look up a local indicator"
    )
    lookup_parser.add_argument(
        "kind", choices=["ip", "domain", "sha256"]
    )
    lookup_parser.add_argument("value")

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
        elif args.command == "intel":
            if args.intel_action == "init":
                path = initialize_database(args.db)
                print(f"IOC database created: {path}")

            elif args.intel_action == "add":
                added = add_indicator(
                    args.db, args.kind, args.value, args.source
                )
                print(
                    "Indicator added." if added
                    else "Indicator already exists."
                )

            elif args.intel_action == "lookup":
                result = find_indicator(
                    args.db, args.kind, args.value
                )
                if result:
                    print(json.dumps(result, indent=2))
                else:
                    print("No indicator match.")
                    return 1

            elif args.intel_action == "import":
                summary = import_indicators_csv(
                    args.db, args.filename
                )
                print(json.dumps(summary, indent=2))

            elif args.intel_action == "status":
                print(json.dumps(database_status(args.db), indent=2))

            elif args.intel_action == "key-store":
                return save_feed_key()

            elif args.intel_action == "refresh":
                summary = refresh_malwarebazaar(args.db)
                print(json.dumps(summary, indent=2))

            elif args.intel_action == "scan-files":
                return scan_local_files(
                    args.db,
                    args.target,
                    args.recursive,
                    args.report,
                )

            elif args.intel_action == "correlate":
                return correlate_logs(
                    args.db, args.filename, args.report
                )

            elif args.intel_action == "list":
                print(json.dumps(list_indicators(args.db), indent=2))

        elif args.command == "logs":
            return analyze_logs(
                args.filename, args.source, args.report
            )
        else:
            parser.print_help()

    except (OSError, ValueError, KeyError, sqlite3.Error) as error:
        parser.exit(1, f"Error: {error}\n")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())