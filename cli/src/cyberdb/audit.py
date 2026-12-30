import json
import os
import platform
import shutil
import subprocess
from pathlib import Path
from cyberdb.mac_audit import run_macos_audit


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

    except (OSError, ValueError, subprocess.TimeoutExpired):
        return None


def read_setting(path):
    try:
        return Path(path).read_text(encoding="utf-8").strip()
    except OSError:
        return "UNKNOWN"


def service_status(name):
    if not shutil.which("systemctl"):
        return "UNKNOWN"

    try:
        result = subprocess.run(
            ["systemctl", "is-active", name],
            capture_output=True,
            text=True,
            timeout=5,
        )

        return result.stdout.strip() or "UNKNOWN"

    except (OSError, subprocess.TimeoutExpired):
        return "UNKNOWN"


def run_windows_audit():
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

    return 0


def run_linux_audit():
    container = (
        Path("/.dockerenv").exists()
        or Path("/run/.containerenv").exists()
    )

    print("\n--- Linux Environment ---")
    print(f"Kernel: {platform.release()}")
    print(f"Architecture: {platform.machine()}")

    get_uid = getattr(os, "geteuid", None)
    uid = get_uid() if get_uid else "UNKNOWN"

    print(f"Effective UID: {uid}")

    print("\n--- Kernel Security Settings ---")

    settings = {
        "ASLR": "/proc/sys/kernel/randomize_va_space",
        "Protected symlinks": "/proc/sys/fs/protected_symlinks",
        "Protected hardlinks": "/proc/sys/fs/protected_hardlinks",
    }

    for name, path in settings.items():
        print(f"{name}: {read_setting(path)}")

    print("\n--- Process Security Settings ---")

    status = read_setting("/proc/self/status")

    for field in ("NoNewPrivs:", "Seccomp:"):
        value = next(
            (
                line.split(":", 1)[1].strip()
                for line in status.splitlines()
                if line.startswith(field)
            ),
            "UNKNOWN",
        )

        print(f"{field} {value}")

    print("\n--- Firewall Service Status ---")

    if container:
        print("Container detected. Host service checks skipped.")
    else:
        for service in ("ufw", "firewalld", "nftables"):
            print(f"{service}: {service_status(service)}")

        print("Service status does not verify firewall rules.")

    if container:
        print("\nResults apply to the container-visible environment.")

    return 0


def run_audit():
    system = platform.system()

    print("\n=== CyberDB System Security Audit ===\n")
    print(f"OS: {system} {platform.release()}")

    if system == "Windows":
        result = run_windows_audit()
    elif system == "Linux":
        result = run_linux_audit()
    elif system == "Darwin":
        result = run_macos_audit()
    else:
        print("Security audit is currently supported on Windows, Linux, and macOS.")
        return 1

    print("\nAudit complete.")
    return result