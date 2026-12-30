import platform
import shutil
import sys


def run_doctor():
    print("\n=== CyberDB System Diagnostics ===\n")

    print(f"OS:       {platform.system()}")
    print(f"Release:  {platform.release()}")
    print(f"Arch:     {platform.machine()}")
    print(f"Python:   {platform.python_version()}")
    print(f"Path:     {sys.executable}")

    print("\n--- Dependencies ---")

    tools = [
        "git",
        "docker",
        "python",
        "pip",
        "ssh",
        "curl",
        "code",
    ]

    for tool in tools:
        status = "OK" if shutil.which(tool) else "NOT FOUND"
        print(f"{tool:<12} [{status}]")

    print("\nDiagnostics complete.")