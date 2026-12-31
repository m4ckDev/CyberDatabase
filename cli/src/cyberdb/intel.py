import ipaddress
import os
import re
import sqlite3

from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path


def normalize_indicator(kind, value):
    kind = kind.strip().lower()
    value = value.strip()

    if kind == "ip":
        if "%" in value:
            raise ValueError("Scoped IP addresses are not supported.")

        return str(ipaddress.ip_address(value))

    if kind == "domain":
        domain = value.rstrip(".").encode("idna").decode("ascii").lower()
        labels = domain.split(".")

        if len(domain) > 253 or len(labels) < 2:
            raise ValueError("Invalid domain indicator.")

        for label in labels:
            if not re.fullmatch(
                r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?",
                label,
            ):
                raise ValueError("Invalid domain indicator.")

        return domain

    if kind == "sha256":
        if not re.fullmatch(r"[a-fA-F0-9]{64}", value):
            raise ValueError("Invalid SHA-256 indicator.")

        return value.lower()

    raise ValueError(f"Unsupported indicator type: {kind}")


def initialize_database(filename):
    path = Path(filename).expanduser().resolve()

    fd = os.open(
        path,
        os.O_CREAT | os.O_EXCL | os.O_WRONLY,
        0o600,
    )
    os.close(fd)

    with closing(sqlite3.connect(path)) as connection:
        with connection:
            connection.execute("""
                CREATE TABLE indicators (
                    id INTEGER PRIMARY KEY,
                    kind TEXT NOT NULL,
                    value TEXT NOT NULL,
                    source TEXT NOT NULL,
                    added_at TEXT NOT NULL,
                    UNIQUE(kind, value)
                )
            """)

            connection.execute("PRAGMA user_version = 1")

    return path


def open_database(filename, readonly=False):
    path = Path(filename).expanduser().resolve()

    if not path.is_file():
        raise FileNotFoundError(f"Database not found: {path}")

    mode = "ro" if readonly else "rw"

    return sqlite3.connect(
        f"{path.as_uri()}?mode={mode}",
        uri=True,
    )


def add_indicator(filename, kind, value, source):
    kind = kind.strip().lower()
    value = normalize_indicator(kind, value)
    source = source.strip()

    if not source or len(source) > 256:
        raise ValueError("A valid indicator source is required.")

    timestamp = datetime.now(timezone.utc).isoformat()

    with closing(open_database(filename)) as connection:
        with connection:
            cursor = connection.execute(
                """
                INSERT INTO indicators
                    (kind, value, source, added_at)
                VALUES (?, ?, ?, ?)
                ON CONFLICT(kind, value) DO NOTHING
                """,
                (kind, value, source, timestamp),
            )

            return cursor.rowcount == 1


def find_indicator(filename, kind, value):
    kind = kind.strip().lower()
    value = normalize_indicator(kind, value)

    with closing(open_database(filename, readonly=True)) as connection:
        connection.row_factory = sqlite3.Row

        row = connection.execute(
            """
            SELECT kind, value, source, added_at
            FROM indicators
            WHERE kind = ? AND value = ?
            """,
            (kind, value),
        ).fetchone()

        return dict(row) if row else None


def list_indicators(filename):
    with closing(open_database(filename, readonly=True)) as connection:
        connection.row_factory = sqlite3.Row

        rows = connection.execute("""
            SELECT kind, value, source, added_at
            FROM indicators
            ORDER BY kind, value
        """).fetchall()

        return [dict(row) for row in rows]



def import_indicators_csv(database, filename):
    import csv

    path = Path(filename).expanduser()

    summary = {
        "processed": 0,
        "added": 0,
        "duplicates": 0,
    }

    with path.open(encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file, strict=True)

        required = {"kind", "value", "source"}

        if (
            not reader.fieldnames
            or set(reader.fieldnames) != required
            or len(reader.fieldnames) != 3
        ):
            raise ValueError(
                "CSV must contain kind,value,source columns."
            )

        with closing(open_database(database)) as connection:
            with connection:
                try:
                    for row in reader:
                        if None in row or any(
                            row.get(field) is None
                            for field in required
                        ):
                            raise ValueError(
                                f"Invalid CSV row at line {reader.line_num}."
                            )

                        kind = row["kind"].strip().lower()
                        source = row["source"].strip()

                        try:
                            value = normalize_indicator(
                                kind, row["value"]
                            )

                            if not source or len(source) > 256:
                                raise ValueError("Invalid source.")

                        except ValueError:
                            raise ValueError(
                                f"Invalid indicator at CSV line "
                                f"{reader.line_num}."
                            ) from None

                        cursor = connection.execute(
                            """
                            INSERT INTO indicators
                                (kind, value, source, added_at)
                            VALUES (?, ?, ?, ?)
                            ON CONFLICT(kind, value) DO NOTHING
                            """,
                            (
                                kind,
                                value,
                                source,
                                datetime.now(timezone.utc).isoformat(),
                            ),
                        )

                        summary["processed"] += 1

                        if cursor.rowcount == 1:
                            summary["added"] += 1
                        else:
                            summary["duplicates"] += 1

                except csv.Error:
                    raise ValueError(
                        f"Malformed CSV near line {reader.line_num}."
                    ) from None

    return summary



def database_status(filename):
    with closing(open_database(filename, readonly=True)) as connection:
        connection.row_factory = sqlite3.Row

        counts = connection.execute("""
            SELECT kind, COUNT(*) AS total
            FROM indicators
            GROUP BY kind
            ORDER BY kind
        """).fetchall()

        total = connection.execute(
            "SELECT COUNT(*) FROM indicators"
        ).fetchone()[0]

        exists = connection.execute("""
            SELECT 1 FROM sqlite_master
            WHERE type = 'table' AND name = 'feed_runs'
        """).fetchone()

        history = []
        total_refreshes = 0

        if exists:
            history = connection.execute("""
                SELECT source, completed_at, received,
                       added, duplicates, rejected
                FROM feed_runs
                ORDER BY id DESC
                LIMIT 5
            """).fetchall()

            total_refreshes = connection.execute(
                "SELECT COUNT(*) FROM feed_runs"
            ).fetchone()[0]

        return {
            "total_indicators": total,
            "indicator_types": {
                row["kind"]: row["total"]
                for row in counts
            },
            "total_refreshes": total_refreshes,
            "recent_refreshes": [
                dict(row) for row in history
            ],
        }