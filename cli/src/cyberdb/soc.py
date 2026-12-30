import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path


def load_events(filename):
    path = Path(filename).expanduser()
    content = path.read_text(encoding="utf-8-sig")

    if not content.strip():
        return []

    try:
        data = json.loads(content)
        events = data if isinstance(data, list) else [data]

    except json.JSONDecodeError:
        events = [
            json.loads(line)
            for line in content.splitlines()
            if line.strip()
        ]

    if not all(isinstance(event, dict) for event in events):
        raise ValueError("Invalid event format.")

    return events


def summarize_windows(events):
    counts = Counter(
        str(event.get("Id", event.get("EventID", "Unknown")))
        for event in events
    )

    summary = {
        "successful_logons": counts["4624"],
        "failed_logons": counts["4625"],
        "account_lockouts": counts["4740"],
        "logoff_events": counts["4634"],
    }

    summary["other_events"] = len(events) - sum(summary.values())

    return summary


def summarize_wazuh(events):
    levels = Counter()
    unknown = 0

    for event in events:
        rule = event.get("rule")

        if not isinstance(rule, dict):
            unknown += 1
            continue

        level = rule.get("level")

        if isinstance(level, bool):
            unknown += 1
        elif isinstance(level, int) and level >= 0:
            levels[level] += 1
        elif isinstance(level, str) and level.isascii() and level.isdigit():
            levels[int(level)] += 1
        else:
            unknown += 1

    return {
        "severity_breakdown": {
            str(level): levels[level]
            for level in sorted(levels)
        },
        "highest_severity": max(levels, default=None),
        "unknown_severity": unknown,
    }


def analyze_logs(filename, source="windows", report=None):
    if source not in ("windows", "wazuh"):
        raise ValueError(f"Unsupported log source: {source}")

    events = load_events(filename)

    results = {
        "schema_version": 1,
        "tool": "CyberDB SOC Log Analyzer",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "source": source,
        "total_events": len(events),
    }

    print("\n=== CyberDB SOC Log Analyzer ===\n")
    print(f"Source: {source.upper()}")
    print(f"Total events: {len(events)}")

    if source == "windows":
        summary = summarize_windows(events)

        print("\n--- Authentication Summary ---")

        for key, count in summary.items():
            print(f"{key.replace('_', ' ').title()}: {count}")

    else:
        summary = summarize_wazuh(events)

        print("\n--- Wazuh Alert Severity ---")

        for level, count in summary["severity_breakdown"].items():
            print(f"Level {level}: {count} alerts")

        print(f"\nHighest severity: {summary['highest_severity']}")
        print(f"Unknown severity: {summary['unknown_severity']}")

    results["summary"] = summary

    if report:
        report_path = Path(report).expanduser().resolve()

        with report_path.open("x", encoding="utf-8") as file:
            json.dump(results, file, indent=2)

        print(f"\nReport saved: {report_path}")

    print("\nAnalysis complete.")
    return 0