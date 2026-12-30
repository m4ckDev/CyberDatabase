import hashlib
import hmac
from pathlib import Path


def calculate_hash(filename, algorithm="sha256"):
    path = Path(filename).expanduser()

    if not path.is_file():
        raise FileNotFoundError(f"File not found: {path}")

    digest = hashlib.new(algorithm)

    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(65536), b""):
            digest.update(chunk)

    return digest.hexdigest()


def hash_file(filename, algorithm="sha256", expected=None):
    result = calculate_hash(filename, algorithm)

    print("\n=== CyberDB File Integrity ===\n")
    print(f"File:      {filename}")
    print(f"Algorithm: {algorithm.upper()}")
    print(f"Hash:      {result}")

    if expected is not None:
        if hmac.compare_digest(result, expected.strip().lower()):
            print("Integrity: VERIFIED")
            return 0

        print("Integrity: MISMATCH")
        return 1

    return 0