from cyberdb.paths import get_repo_root


def show_learning():
    root = get_repo_root()

    categories = {
        "Education": "education",
        "Certifications": "certifications",
        "Training": "training",
        "Career Roadmap": "roadmap",
        "Knowledge Base": "knowledge-base",
        "Cheat Sheets": "cheatsheets",
    }

    print("\n=== CyberDB Learning Catalog ===\n")

    for name, directory in categories.items():
        path = root / directory

        if path.is_dir():
            count = sum(1 for _ in path.rglob("*.md"))
            print(f"[+] {name:<20} {count} documents")
            print(f"    {path.relative_to(root)}")
        else:
            print(f"[-] {name}: Not found")

    print()


def show_tools():
    root = get_repo_root()

    categories = {
        "Blue Team": "blue-team",
        "Cloud Security": "cloud-security",
        "Hardware": "hardware",
        "Homelab": "homelab",
        "Reports": "reports",
        "Templates": "templates",
    }

    print("\n=== CyberDB Security Catalog ===\n")

    for name, directory in categories.items():
        path = root / directory

        if path.is_dir():
            print(f"[+] {name}")
            print(f"    Location: {directory}")

            if (path / "README.md").is_file():
                print(f"    Guide: {directory}/README.md")

            print()
        else:
            print(f"[-] {name}: Not found")



def show_labs():
    root = get_repo_root()
    lab_dir = root / "labs"

    print("\n=== CyberDB Training Labs ===\n")

    if not lab_dir.is_dir():
        print("Lab directory not found.")
        return

    labs = sorted(
        path for path in lab_dir.iterdir()
        if path.is_dir() and not path.name.startswith(".")
    )

    for lab in labs:
        name = lab.name.replace("-", " ").replace("_", " ").title()

        print(f"[+] {name}")
        print(f"    Location: {lab.relative_to(root)}")

        if (lab / "README.md").is_file():
            print(f"    Guide: {lab.relative_to(root)}/README.md")

        print()

    print(f"Total lab categories: {len(labs)}")