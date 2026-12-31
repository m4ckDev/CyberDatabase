import json
import re

from contextlib import closing
from datetime import datetime, timezone
from functools import lru_cache
from pathlib import Path

from cyberdb.intel import open_database, normalize_indicator
from cyberdb.soc import iter_events


FIELDS = {
    "ip": (
        "data.srcip",
        "data.dstip",
        "data.win.eventdata.ipAddress",
        "data.win.eventdata.sourceIp",
        "data.win.eventdata.destinationIp",
    ),
    "domain": (
        "data.srcdomain",
        "data.dstdomain",
        "data.win.eventdata.queryName",
    ),
    "sha256": (
        "syscheck.sha256_after",
        "data.sha256",
        "data.win.eventdata.sha256",
    ),
}


def get_field(event, path):
    current = event

    for part in path.split("."):
        if not isinstance(current, dict):
            return None

        current = current.get(part)

    return current


def extract_indicators(event):
    candidates = set()

    for kind, fields in FIELDS.items():
        for field in fields:
            value = get_field(event, field)

            if not isinstance(value, str):
                continue

            try:
                normalized = normalize_indicator(kind, value)
                candidates.add((kind, normalized))

            except ValueError:
                continue

    hashes = get_field(event, "data.win.eventdata.hashes")

    if isinstance(hashes, str):
        for match in re.finditer(
            r"(?:^|[,;\s])SHA256=([a-fA-F0-9]{64})(?=$|[,;\s])",
            hashes,
            flags=re.IGNORECASE,
        ):
            candidates.add(("sha256", match.group(1).lower()))

    return candidates


def correlate_logs(database, filename, report=None):
    total_events = 0
    matched_events = 0
    matches = {}

    with closing(open_database(database, readonly=True)) as connection:

        @lru_cache(maxsize=4096)
        def lookup(kind, value):
            return connection.execute(
                """
                SELECT source, added_at
                FROM indicators
                WHERE kind = ? AND value = ?
                """,
                (kind, value),
            ).fetchone()

        for event in iter_events(filename):
            total_events += 1
            event_matched = False

            for kind, value in extract_indicators(event):
                indicator = lookup(kind, value)

                if indicator is None:
                    continue

                event_matched = True
                key = (kind, value)

                if key not in matches:
                    matches[key] = {
                        "kind": kind,
                        "value": value,
                        "source": indicator[0],
                        "events": 0,
                    }

                matches[key]["events"] += 1

            if event_matched:
                matched_events += 1

    findings = sorted(
        matches.values(),
        key=lambda item: (
            -item["events"],
            item["kind"],
            item["value"],
        ),
    )

    results = {
        "schema_version": 1,
        "tool": "CyberDB IOC Correlation",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "source": "wazuh",
        "summary": {
            "events_analyzed": total_events,
            "matched_events": matched_events,
            "unique_indicators_matched": len(findings),
        },
        "findings": findings,
    }

    print("\n=== CyberDB Threat Intelligence Correlation ===\n")
    print(f"Events analyzed: {total_events}")
    print(f"Matched events:  {matched_events}")
    print(f"Unique matches:  {len(findings)}")

    for finding in findings:
        print(
            f"[MATCH] {finding['kind'].upper()} "
            f"{finding['value']} | "
            f"Events: {finding['events']} | "
            f"Source: {finding['source']}"
        )

    if report:
        output = Path(report).expanduser().resolve()

        with output.open("x", encoding="utf-8") as file:
            json.dump(results, file, indent=2)

        print(f"\nReport saved: {output}")

    print("\nIndicator matches require analyst review.")
    return 0