import json
import platform
import subprocess


def query_powershell(command):
    try:
        result = subprocess.run(
            [
                "powershell.exe",
                "-NoProfile",
                "-NonInteractive",
                "-Command",
                command,
            ],
            capture_output=True,
            text=True,
            timeout=30,
        )

        if result.returncode != 0:
            return None

        return json.loads(result.stdout)

    except (
        OSError,
        ValueError,
        subprocess.TimeoutExpired,
    ):
        return None


def run_audit():
    print("\n=== CyberDB System Security Audit ===\n")
    print(f"OS: {platform.system()} {platform.release()}")

    if platform.system() != "Windows":
        print("Security audit is currently supported on Windows.")
        return 1

    print("\n--- Windows Firewall ---")

    firewall = query_powershell(
        "Get-NetFirewallProfile -ErrorAction Stop | "
        "Select-Object Name,Enabled | ConvertTo-Json -Compress"
    )

    if firewall is None:
        print("[UNKNOWN] Unable to retrieve firewall status.")
    else:
        if isinstance(firewall, dict):
            firewall = [firewall]

        for profile in firewall:
            status = (
                "ENABLED" if profile.get("Enabled") is True
                else "DISABLED" if profile.get("Enabled") is False
                else "UNKNOWN"
            )

            print(f"[{status}] {profile.get('Name', 'Unknown')}")

    print("\n--- Microsoft Defender ---")

    defender = query_powershell(
        "Get-MpComputerStatus -ErrorAction Stop | "
        "Select-Object AntivirusEnabled,"
        "RealTimeProtectionEnabled,"
        "AntivirusSignatureLastUpdated | "
        "ConvertTo-Json -Compress"
    )

    if defender is None:
        print("[UNKNOWN] Defender status unavailable.")
    else:
        for key, value in defender.items():
            print(f"{key}: {value}")

    print("\nAudit complete.")
    return 0