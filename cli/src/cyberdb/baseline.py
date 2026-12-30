import json
from pathlib import Path
from datetime import datetime, timezone

from cyberdb.integrity import calculate_hash


def scan_directory(directory, exclude=None):
    root = Path(directory).expanduser().resolve()

    if not root.is_dir():
        raise NotADirectoryError(f"Directory not found: {root}")

    files = {}

    for path in sorted(root.rglob("*")):
        if path.is_symlink() or not path.is_file():
            continue

        if exclude and path.resolve() == exclude:
            continue

        relative = path.relative_to(root)

        if ".git" in relative.parts:
            continue

        files[relative.as_posix()] = calculate_hash(path)

    return files


def create_baseline(directory, output):
    output = Path(output).expanduser().resolve()

    baseline = {
        "version": 1,
        "created": datetime.now(timezone.utc).isoformat(),
        "algorithm": "sha256",
        "files": scan_directory(directory, exclude=output),
    }

    with output.open("x", encoding="utf-8") as file:
        json.dump(baseline, file, indent=2)

    print("\n=== CyberDB Integrity Baseline ===\n")
    print(f"Files indexed: {len(baseline['files'])}")
    print(f"Baseline saved: {output}")

    return 0


def check_baseline(directory, baseline_file, report=None):
    root = Path(directory).expanduser().resolve()
    baseline_path = Path(baseline_file).expanduser().resolve()

    with baseline_path.open(encoding="utf-8") as file:
        baseline = json.load(file)

    if baseline.get("algorithm") != "sha256":
        raise ValueError("Unsupported baseline algorithm.")

    original = baseline["files"]
    current = scan_directory(root, exclude=baseline_path)

    added = sorted(current.keys() - original.keys())
    deleted = sorted(original.keys() - current.keys())
    modified = sorted(
        name for name in original.keys() & current.keys()
        if original[name] != current[name]
    )

    changed = bool(added or deleted or modified)

    results = {
        "schema_version": 1,
        "tool": "CyberDB File Integrity",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "directory": str(root),
        "algorithm": "sha256",
        "status": "changes_detected" if changed else "verified",
        "summary": {
            "added": len(added),
            "deleted": len(deleted),
            "modified": len(modified),
        },
        "changes": {
            "added": added,
            "deleted": deleted,
            "modified": modified,
        },
    }

    print("\n=== CyberDB Integrity Report ===\n")

    for name in added:
        print(f"[ADDED]    {name}")

    for name in deleted:
        print(f"[DELETED]  {name}")

    for name in modified:
        print(f"[MODIFIED] {name}")

    print(f"\nAdded:    {len(added)}")
    print(f"Deleted:  {len(deleted)}")
    print(f"Modified: {len(modified)}")

    if report:
        report_path = Path(report).expanduser().resolve()

        if report_path.is_relative_to(root):
            raise ValueError(
                "Store reports outside the monitored directory."
            )

        with report_path.open("x", encoding="utf-8") as file:
            json.dump(results, file, indent=2)

        print(f"\nReport saved: {report_path}")

    if changed:
        print("\nIntegrity status: CHANGES DETECTED")
        return 1

    print("\nIntegrity status: VERIFIED")
    return 0