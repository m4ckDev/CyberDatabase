#!/usr/bin/env python3
"""Read an unsolicited service banner from one authorized lab TCP port."""

import argparse
import json
import socket
from _lab_scope import add_authorization, lab_address, port_number, TIMEOUT


def inspect(host, port):
    address = lab_address(host)
    with socket.create_connection((address, port), timeout=TIMEOUT) as connection:
        try:
            data = connection.recv(256)
        except socket.timeout:
            data = b""
    return {
        "host": address,
        "port": port,
        "tcp_connected": True,
        "banner": data.decode("utf-8", errors="replace") or None,
        "note": "One connection; no application data sent. A missing banner "
                "does not identify the service. Banners may be inaccurate.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("host")
    parser.add_argument("port", type=port_number)
    add_authorization(parser)
    args = parser.parse_args()
    try:
        print(json.dumps(inspect(args.host, args.port), indent=2))
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Banner Bandit: {exc}\n")


if __name__ == "__main__":
    main()
