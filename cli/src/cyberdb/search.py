from cyberdb.paths import get_repo_root


def search_documents(query):
    root = get_repo_root()
    folders = [
        "education",
        "certifications",
        "training",
        "knowledge-base",
        "cheatsheets",
        "roadmap",
    ]

    results = []
    query = query.casefold()

    for folder in folders:
        for path in (root / folder).rglob("*.md"):
            try:
                content = path.read_text(encoding="utf-8")

                if query in content.casefold() or query in path.name.casefold():
                    results.append(path.relative_to(root))

            except (OSError, UnicodeError):
                continue

    print(f"\n=== Search Results ({len(results)}) ===\n")

    for index, path in enumerate(sorted(results), start=1):
        print(f"{index:03}. {path}")

    if not results:
        print("No matching documents found.")

    print()