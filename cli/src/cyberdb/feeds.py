import json
import os

from contextlib import closing
from datetime import datetime, timedelta, timezone
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import (
    Request,
    build_opener,
    HTTPRedirectHandler,
)

from cyberdb import __version__
from cyberdb.intel import open_database, normalize_indicator
from cyberdb.credentials import load_feed_key


SOURCE = "MalwareBazaar"
ENDPOINT = "https://mb-api.abuse.ch/api/v1/"
REFRESH_INTERVAL = timedelta(hours=1)
MAX_RESPONSE_SIZE = 4 * 1024 * 1024


class NoRedirect(HTTPRedirectHandler):

    def redirect_request(self, *args, **kwargs):
        return None


def last_refresh(database):
    with closing(
        open_database(database, readonly=True)
    ) as connection:

        exists = connection.execute(
            """
            SELECT 1 FROM sqlite_master
            WHERE type = 'table' AND name = 'feed_runs'
            """
        ).fetchone()

        if not exists:
            return None

        row = connection.execute(
            """
            SELECT completed_at
            FROM feed_runs
            WHERE source = ?
            ORDER BY id DESC
            LIMIT 1
            """,
            (SOURCE,),
        ).fetchone()

        return datetime.fromisoformat(row[0]) if row else None


def fetch_malwarebazaar_metadata(api_key):
    payload = urlencode({
        "query": "get_recent",
        "selector": "100",
    }).encode("utf-8")

    request = Request(
        ENDPOINT,
        data=payload,
        headers={
            "Auth-Key": api_key,
            "Content-Type": "application/x-www-form-urlencoded",
            "User-Agent": f"CyberDB/{__version__}",
        },
        method="POST",
    )

    opener = build_opener(NoRedirect())

    try:
        with opener.open(request, timeout=30) as response:
            content = response.read(MAX_RESPONSE_SIZE + 1)

    except HTTPError as error:
        raise ValueError(
            f"Feed request failed: HTTP {error.code}."
        ) from None

    except (URLError, TimeoutError):
        raise ValueError(
            "Unable to contact approved feed endpoint."
        ) from None

    if len(content) > MAX_RESPONSE_SIZE:
        raise ValueError("Feed response exceeds maximum size.")

    try:
        result = json.loads(content)
    except ValueError:
        raise ValueError("Invalid feed response.") from None

    if not isinstance(result, dict):
        raise ValueError("Invalid feed response.")

    if result.get("query_status") == "no_results":
        return []

    if result.get("query_status") != "ok":
        raise ValueError("Feed provider rejected the request.")

    records = result.get("data")

    if not isinstance(records, list) or len(records) > 100:
        raise ValueError("Unexpected feed dataset format.")

    return records


def refresh_malwarebazaar(database, api_key=None):
    api_key = api_key or os.environ.get(
        "CYBERDB_MALWAREBAZAAR_KEY"
    )

    if not api_key:
        api_key = load_feed_key()

    if not api_key:
        raise ValueError("No feed API key configured.")

    previous = last_refresh(database)
    now = datetime.now(timezone.utc)

    if previous and now - previous < REFRESH_INTERVAL:
        return {
            "source": SOURCE,
            "status": "skipped",
            "reason": "Refresh interval has not elapsed.",
            "last_refresh": previous.isoformat(),
        }

    records = fetch_malwarebazaar_metadata(api_key)

    summary = {
        "source": SOURCE,
        "status": "updated",
        "received": len(records),
        "added": 0,
        "duplicates": 0,
        "rejected": 0,
    }

    completed = datetime.now(timezone.utc).isoformat()

    with closing(open_database(database)) as connection:
        with connection:

            connection.execute("""
                CREATE TABLE IF NOT EXISTS feed_runs (
                    id INTEGER PRIMARY KEY,
                    source TEXT NOT NULL,
                    completed_at TEXT NOT NULL,
                    received INTEGER NOT NULL,
                    added INTEGER NOT NULL,
                    duplicates INTEGER NOT NULL,
                    rejected INTEGER NOT NULL
                )
            """)

            for record in records:
                if not isinstance(record, dict):
                    summary["rejected"] += 1
                    continue

                value = record.get("sha256_hash")

                if not isinstance(value, str):
                    summary["rejected"] += 1
                    continue

                try:
                    indicator = normalize_indicator(
                        "sha256", value
                    )
                except ValueError:
                    summary["rejected"] += 1
                    continue

                cursor = connection.execute(
                    """
                    INSERT INTO indicators
                        (kind, value, source, added_at)
                    VALUES (?, ?, ?, ?)
                    ON CONFLICT(kind, value) DO NOTHING
                    """,
                    ("sha256", indicator, SOURCE, completed),
                )

                if cursor.rowcount == 1:
                    summary["added"] += 1
                else:
                    summary["duplicates"] += 1

            connection.execute(
                """
                INSERT INTO feed_runs
                    (
                        source, completed_at, received,
                        added, duplicates, rejected
                    )
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    SOURCE,
                    completed,
                    summary["received"],
                    summary["added"],
                    summary["duplicates"],
                    summary["rejected"],
                ),
            )

    summary["completed_at"] = completed

    return summary