from pathlib import Path


def get_repo_root():
    current = Path(__file__).resolve()

    for parent in current.parents:
        if (parent / "CYBERDATABASE_MANIFEST.md").is_file():
            return parent

    raise FileNotFoundError(
        "CyberDatabase repository not found."
    )