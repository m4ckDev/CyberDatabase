import json
import os
import sqlite3
import sys
from pathlib import Path

from cyberdb import __version__
from cyberdb.doctor import run_doctor
from cyberdb.catalog import show_tools, show_labs, show_learning
from cyberdb.search import search_documents
from cyberdb.integrity import hash_file
from cyberdb.baseline import create_baseline, check_baseline
from cyberdb.audit import run_audit
from cyberdb.soc import analyze_logs
from cyberdb.intel import database_status, import_indicators_csv
from cyberdb.feeds import refresh_malwarebazaar
from cyberdb.correlation import correlate_logs


def colorize(text, code):
    if (
        sys.stdout.isatty()
        and "NO_COLOR" not in os.environ
        and os.environ.get("TERM") != "dumb"
    ):
        return f"\033[{code}m{text}\033[0m"

    return text


def show_menu():
    import platform
    import shutil

    width = shutil.get_terminal_size(fallback=(80, 24)).columns
    wide = width >= 88

    line = colorize("=" * (86 if wide else 54), "36")

    print(f"\n{line}")
    print(colorize("   CYBERDB // SECURITY OPERATIONS CONSOLE", "1;36"))
    print(f"   v{__version__} | m4ckDev | {platform.system()}")
    print(line)

    if wide:
        print(colorize(
            f"{'   RESOURCE CENTER':<43}SECURITY OPERATIONS",
            "1;36",
        ))

        rows = [
            ("[1] Security Tool Catalog", "[5] System Diagnostics"),
            ("[2] Training Labs", "[6] File Integrity Checker"),
            ("[3] Learning Resources", "[7] System Security Audit"),
            ("[4] Knowledge Base Search", "[8] Windows Log Analyzer"),
            ("", "[9] Wazuh Alert Analyzer"),
        ]

        for left, right in rows:
            print(f"   {left:<40}{right}")

    else:
        print(colorize("\n   RESOURCE CENTER", "1;36"))
        print("   [1] Security Tool Catalog")
        print("   [2] Training Labs")
        print("   [3] Learning Resources")
        print("   [4] Knowledge Base Search")

        print(colorize("\n   SECURITY OPERATIONS", "1;36"))
        print("   [5] System Diagnostics")
        print("   [6] File Integrity Checker")
        print("   [7] System Security Audit")
        print("   [8] Windows Log Analyzer")
        print("   [9] Wazuh Alert Analyzer")

    print(colorize("\n   INTEGRITY MANAGEMENT", "1;36"))
    print("   [10] Create Directory Baseline")
    print("   [11] Verify Directory Baseline")

    print(colorize("\n   THREAT INTELLIGENCE", "1;36"))
    print("   [12] Intelligence Database Status")
    print("   [13] Refresh Approved Feed")
    print("   [14] Import IOC Dataset")
    print("   [15] Correlate Wazuh Alerts")

    print("\n   [0] Exit")
    print(f"\n{line}")


def dashboard_hash():
    filename = input("File path > ").strip()

    if not filename:
        return

    algorithm = input("Algorithm [sha256/sha512] (sha256) > ").strip()
    algorithm = algorithm.lower() or "sha256"

    if algorithm not in ("sha256", "sha512"):
        print("Unsupported algorithm.")
        return

    expected = input("Expected hash (optional) > ").strip()

    hash_file(filename, algorithm, expected or None)


def dashboard_logs(source):
    filename = input("JSON log file > ").strip()

    if not filename:
        return

    report = input("JSON report path (optional) > ").strip()
    analyze_logs(filename, source, report or None)


def dashboard_create_baseline():
    directory = input("Directory to monitor > ").strip()
    output = input("Baseline output path > ").strip()

    if directory and output:
        create_baseline(directory, output)
    else:
        print("Directory and output path are required.")


def dashboard_check_baseline():
    directory = input("Directory to verify > ").strip()
    baseline = input("Baseline file > ").strip()
    report = input("JSON report path (optional) > ").strip()

    if directory and baseline:
        check_baseline(directory, baseline, report or None)
    else:
        print("Directory and baseline file are required.")


def dashboard_intel_database():
    configured = os.environ.get("CYBERDB_INTEL_DB")

    if configured:
        default = Path(configured)
    elif os.environ.get("LOCALAPPDATA"):
        default = Path(os.environ["LOCALAPPDATA"]) / "CyberDB" / "intel.sqlite3"
    else:
        default = Path.home() / ".cyberdb" / "intel.sqlite3"

    value = input(f"IOC database [{default}] > ").strip()
    return value or str(default)


def dashboard_intel_status():
    database = dashboard_intel_database()
    print(json.dumps(database_status(database), indent=2))


def dashboard_intel_refresh():
    if os.environ.get("CYBERDB_OFFLINE") == "1":
        print("Feed updates are disabled in offline mode.")
        return

    database = dashboard_intel_database()
    print(json.dumps(refresh_malwarebazaar(database), indent=2))


def dashboard_intel_import():
    database = dashboard_intel_database()
    filename = input("Approved IOC CSV file > ").strip()

    if filename:
        print(json.dumps(
            import_indicators_csv(database, filename), indent=2
        ))


def dashboard_intel_correlate():
    database = dashboard_intel_database()
    filename = input("Wazuh alert export > ").strip()
    report = input("JSON report path (optional) > ").strip()

    if filename:
        correlate_logs(database, filename, report or None)


def run_dashboard():
    while True:
        show_menu()

        try:
            choice = input(
                colorize("CyberDB > ", "1;36")
            ).strip()

            if choice == "0":
                print("Closing CyberDB console.")
                return 0

            elif choice == "1":
                show_tools()

            elif choice == "2":
                show_labs()

            elif choice == "3":
                show_learning()

            elif choice == "4":
                query = input("Search keyword > ").strip()

                if query:
                    search_documents(query)

            elif choice == "5":
                run_doctor()

            elif choice == "6":
                dashboard_hash()

            elif choice == "7":
                run_audit()

            elif choice == "8":
                dashboard_logs("windows")

            elif choice == "9":
                dashboard_logs("wazuh")

            elif choice == "10":
                dashboard_create_baseline()

            elif choice == "11":
                dashboard_check_baseline()

            elif choice == "12":
                dashboard_intel_status()

            elif choice == "13":
                dashboard_intel_refresh()

            elif choice == "14":
                dashboard_intel_import()

            elif choice == "15":
                dashboard_intel_correlate()

            else:
                print(colorize("Invalid selection.", "31"))

        except (KeyboardInterrupt, EOFError):
            print("\nClosing CyberDB console.")
            return 0

        except (OSError, ValueError, KeyError, sqlite3.Error) as error:
            print(colorize(f"Error: {error}", "31"))

        if sys.stdin.isatty() and sys.stdout.isatty():
            try:
                input("\nPress Enter to return to the menu...")
            except (KeyboardInterrupt, EOFError):
                return 0
