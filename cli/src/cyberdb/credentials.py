import getpass
import platform
import sys
import warnings


SERVICE = "CyberDB.MalwareBazaar"
ACCOUNT = "api-key"


def windows_vault(required=False):
    if platform.system() != "Windows":
        if required:
            raise ValueError(
                "Native credential storage currently supports Windows."
            )
        return None

    try:
        from keyring.backends.Windows import WinVaultKeyring

        backend = WinVaultKeyring()

        if backend.priority <= 0:
            raise RuntimeError("Backend unavailable.")

        return backend

    except (ImportError, RuntimeError):
        if required:
            raise ValueError(
                "Install CyberDB's optional credentials dependency."
            ) from None

        return None


def save_feed_key():
    backend = windows_vault(required=True)

    if not sys.stdin.isatty():
        raise ValueError("An interactive terminal is required.")

    try:
        with warnings.catch_warnings():
            warnings.simplefilter("error", getpass.GetPassWarning)

            key = getpass.getpass(
                "MalwareBazaar API key: "
            ).strip()

    except getpass.GetPassWarning:
        raise ValueError(
            "Secure password input unavailable."
        ) from None

    if not key:
        raise ValueError("API key cannot be empty.")

    try:
        backend.set_password(SERVICE, ACCOUNT, key)
    except Exception:
        raise ValueError(
            "Unable to save CyberDB credential."
        ) from None

    print("CyberDB feed credential stored in Windows Credential Manager.")
    return 0


def load_feed_key():
    backend = windows_vault()

    if backend is None:
        return None

    try:
        return backend.get_password(SERVICE, ACCOUNT)
    except Exception:
        raise ValueError(
            "Unable to access CyberDB credential."
        ) from None