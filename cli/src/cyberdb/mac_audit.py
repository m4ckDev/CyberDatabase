import subprocess


def query_status(command):
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=15,
        )

        if result.returncode != 0:
            return "UNKNOWN"

        return result.stdout.strip() or "UNKNOWN"

    except (OSError, subprocess.TimeoutExpired):
        return "UNKNOWN"


def run_macos_audit():
    checks = {
        "FileVault": [
            "/usr/bin/fdesetup", "status"
        ],
        "Gatekeeper": [
            "/usr/sbin/spctl", "--status"
        ],
        "System Integrity Protection": [
            "/usr/bin/csrutil", "status"
        ],
        "Application Firewall": [
            "/usr/libexec/ApplicationFirewall/socketfilterfw",
            "--getglobalstate",
        ],
    }

    print("\n--- macOS Security Controls ---")

    for name, command in checks.items():
        status = query_status(command)
        print(f"\n{name}:")
        print(f"  {status}")

    return 0