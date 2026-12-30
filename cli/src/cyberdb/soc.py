import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path


def validate_event(event):
    if not isinstance(event, dict):
        raise ValueError("Invalid event format.")

    return event


def iter_events(filename):
    path = Path(filename).expanduser()

    with path.open(encoding="utf-8-sig") as stream:
        first_line = None
        first_number = 0

        for number, line in enumerate(stream, start=1):
            if line.strip():
                first_line = line
                first_number = number
                break

        if first_line is None:
            return

        # Preserve compatibility with standard JSON arrays.
        if first_line.lstrip().startswith("["):
            stream.seek(0)
            data = json.load(stream)

            for event in data:
                yield validate_event(event)

            return

        # Detect newline-delimited JSON.
        try:
            first_event = json.loads(first_line)

        except json.JSONDecodeError:
            # Support a formatted, multiline JSON object.
            stream.seek(0)
            yield validate_event(json.load(stream))
            return

        yield validate_event(first_event)

        for number, line in enumerate(
            stream, start=first_number + 1
        ):
            if not line.strip():
                continue

            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                raise ValueError(
                    f"Invalid JSON event on line {number}."
                ) from None

            yield validate_event(event)


def load_events(filename):
    # Backward-compatible helper for small files and tests.
    return list(iter_events(filename))


def summarize_windows(events):
    summary = {
        "successful_logons": 0,
        "failed_logons": 0,
        "account_lockouts": 0,
        "logoff_events": 0,
        "other_events": 0,
    }

    mapping = {
        "4624": "successful_logons",
        "4625": "failed_logons",
        "4740": "account_lockouts",
        "4634": "logoff_events",
    }

    for event in events:
        event_id = str(
            event.get("Id", event.get("EventID", "Unknown"))
        )

        category = mapping.get(event_id, "other_events")
        summary[category] += 1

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

    total = 0

    def counted_events():
        nonlocal total

        for event in iter_events(filename):
            total += 1
            yield event

    if source == "windows":
        summary = summarize_windows(counted_events())
    else:
        summary = summarize_wazuh(counted_events())

    results = {
        "schema_version": 1,
        "tool": "CyberDB SOC Log Analyzer",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "source": source,
        "total_events": total,
        "summary": summary,
    }

    print("\n=== CyberDB SOC Log Analyzer ===\n")
    print(f"Source: {source.upper()}")
    print(f"Total events: {total}")

    if source == "windows":
        print("\n--- Authentication Summary ---")

        for key, count in summary.items():
            print(f"{key.replace('_', ' ').title()}: {count}")

    else:
        print("\n--- Wazuh Alert Severity ---")

        for level, count in summary["severity_breakdown"].items():
            print(f"Level {level}: {count} alerts")

        print(f"\nHighest severity: {summary['highest_severity']}")
        print(f"Unknown severity: {summary['unknown_severity']}")

    if report:
        report_path = Path(report).expanduser().resolve()

        with report_path.open("x", encoding="utf-8") as file:
            json.dump(results, file, indent=2)

        print(f"\nReport saved: {report_path}")

    print("\nAnalysis complete.")
    return 0