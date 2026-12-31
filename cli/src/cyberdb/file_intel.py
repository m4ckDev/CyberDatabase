import hashlib
import json
import os
import stat
import sys
import time

from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path

from cyberdb.intel import open_database


def is_link(metadata):
    return (
        stat.S_ISLNK(metadata.st_mode)
        or bool(
            getattr(metadata, "st_file_attributes", 0)
            & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400)
        )
    )


def scan_local_files(database, target, recursive=False, report=None):
    root = Path(target).expanduser()

    if is_link(root.lstat()):
        raise ValueError("Link and reparse-point targets are not supported.")

    root = root.resolve()

    if not root.is_file() and not root.is_dir():
        raise ValueError("Target must be a regular file or directory.")

    report_path = (
        Path(report).expanduser().resolve()
        if report else None
    )

    if report_path:
        if report_path.exists():
            raise FileExistsError(f"Report already exists: {report_path}")

        if root.is_dir() and report_path.is_relative_to(root):
            raise ValueError(
                "Store reports outside the inspected directory."
            )

    checked = 0
    attempted = 0
    errors = 0
    skipped = 0
    indicator_count = 0
    processed_bytes = 0
    total_bytes = 0
    planned = []
    matches = []
    cancelled = False
    start = time.monotonic()
    last_update = 0
    progress_enabled = sys.stderr.isatty()

    def walk_error(error):
        nonlocal errors
        errors += 1

    def consider(path):
        nonlocal skipped, errors, total_bytes

        try:
            metadata = path.lstat()

            if is_link(metadata) or not stat.S_ISREG(metadata.st_mode):
                skipped += 1
                return

            planned.append(path)
            total_bytes += metadata.st_size

        except OSError:
            errors += 1

    def show_progress(force=False):
        nonlocal last_update

        if not progress_enabled:
            return

        now = time.monotonic()

        if not force and now - last_update < 0.25:
            return

        last_update = now
        elapsed = max(now - start, 0.001)
        speed = processed_bytes / elapsed
        remaining = max(total_bytes - processed_bytes, 0)
        eta = remaining / speed if speed else 0

        ratio = min(processed_bytes / total_bytes, 1) if total_bytes else 0
        filled = int(ratio * 20)
        bar = "#" * filled + "-" * (20 - filled)

        print(
            f"\r[{bar}] {ratio * 100:5.1f}% | "
            f"{attempted}/{len(planned)} files | "
            f"{speed / 1048576:.1f} MiB/s | "
            f"ETA {eta:.0f}s",
            end="",
            file=sys.stderr,
            flush=True,
        )

    def hash_file(path):
        nonlocal processed_bytes

        before = path.lstat()

        if is_link(before) or not stat.S_ISREG(before.st_mode):
            raise OSError("File type changed.")

        digest = hashlib.sha256()
        bytes_read = 0

        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1048576), b""):
                digest.update(chunk)
                bytes_read += len(chunk)
                processed_bytes += len(chunk)
                show_progress()

        after = path.lstat()

        if (
            before.st_size != after.st_size
            or before.st_mtime_ns != after.st_mtime_ns
            or bytes_read != before.st_size
        ):
            raise OSError("File changed during assessment.")

        return digest.hexdigest()

    try:
        print("Discovering files...")

        if root.is_file():
            consider(root)
        else:
            for directory, folders, filenames in os.walk(
                root,
                followlinks=False,
                onerror=walk_error,
            ):
                if not recursive:
                    folders.clear()
                else:
                    safe_folders = []

                    for folder in folders:
                        try:
                            if is_link((Path(directory) / folder).lstat()):
                                skipped += 1
                            else:
                                safe_folders.append(folder)
                        except OSError:
                            errors += 1

                    folders[:] = safe_folders

                for filename in filenames:
                    consider(Path(directory) / filename)

        print(f"Files discovered: {len(planned)}")
        print(f"Data to inspect: {total_bytes / 1048576:.2f} MiB")

        start = time.monotonic()

        with closing(
            open_database(database, readonly=True)
        ) as connection:

            indicator_count = connection.execute("""
                SELECT COUNT(*) FROM indicators
                WHERE kind = 'sha256'
            """).fetchone()[0]

            print(f"SHA-256 indicators available: {indicator_count}")

            if not indicator_count:
                print("Warning: No SHA-256 indicators available.")

            for path in planned:
                try:
                    digest = hash_file(path)

                    indicator = connection.execute(
                        """
                        SELECT source FROM indicators
                        WHERE kind = 'sha256' AND value = ?
                        """,
                        (digest,),
                    ).fetchone()

                    checked += 1

                    if indicator:
                        matches.append({
                            "file": (
                                path.relative_to(root).as_posix()
                                if root.is_dir()
                                else path.name
                            ),
                            "sha256": digest,
                            "source": indicator[0],
                        })

                except OSError:
                    errors += 1

                attempted += 1
                show_progress()

        show_progress(force=True)

    except KeyboardInterrupt:
        cancelled = True

    if progress_enabled:
        print(file=sys.stderr)

    elapsed = time.monotonic() - start

    results = {
        "schema_version": 2,
        "tool": "CyberDB Local File Intelligence",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "status": "cancelled" if cancelled else "completed",
        "summary": {
            "files_discovered": len(planned),
            "files_checked": checked,
            "matches": len(matches),
            "errors": errors,
            "skipped": skipped,
            "sha256_indicators": indicator_count,
            "bytes_processed": processed_bytes,
            "duration_seconds": round(elapsed, 2),
        },
        "findings": matches,
    }

    print("\n=== CyberDB Local File Intelligence ===\n")
    print(f"Status:        {results['status'].upper()}")
    print(f"Files checked: {checked}/{len(planned)}")
    print(f"Matches:       {len(matches)}")
    print(f"Read errors:   {errors}")
    print(f"Skipped:       {skipped}")
    print(f"Duration:      {elapsed:.2f} seconds")

    for match in matches:
        print(
            f"[MATCH] {match['file']} | "
            f"Source: {match['source']}"
        )

    if report_path:
        with report_path.open("x", encoding="utf-8") as file:
            json.dump(results, file, indent=2)

        print(f"\nReport saved: {report_path}")

    print("\nMatches require analyst review.")

    if cancelled:
        return 130

    return 1 if matches or errors else 0