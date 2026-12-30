import os
from pathlib import Path


def get_repo_root():
    configured = os.environ.get("CYBERDB_ROOT")

    if configured:
        root = Path(configured).expanduser().resolve()

        if (root / "CYBERDATABASE_MANIFEST.md").is_file():
            return root

        raise FileNotFoundError(
            f"Invalid CYBERDB_ROOT: {root}"
        )

    locations = [
        Path.cwd(),
        Path(__file__).resolve().parent,
    ]

    for location in locations:
        for candidate in (location, *location.parents):
            if (candidate / "CYBERDATABASE_MANIFEST.md").is_file():
                return candidate

    raise FileNotFoundError(
        "CyberDatabase repository not found. "
        "Set the CYBERDB_ROOT environment variable."
    )