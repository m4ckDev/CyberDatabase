#!/usr/bin/env python3
"""Check a verified TLS handshake and certificate on one lab service."""

import argparse
import json
import socket
import ssl
from datetime import datetime, timezone
from _lab_scope import add_authorization, add_ca_file, lab_address, port_number, TIMEOUT


def inspect(host, port=443, ca_file=None):
    address = lab_address(host)
    context = ssl.create_default_context(cafile=ca_file)
    with socket.create_connection((address, port), timeout=TIMEOUT) as connection:
        with context.wrap_socket(connection, server_hostname=address) as secured:
            cert = secured.getpeercert()
            expiry = datetime.fromtimestamp(
                ssl.cert_time_to_seconds(cert["notAfter"]), timezone.utc)
            days = (expiry - datetime.now(timezone.utc)).days
            return {
                "host": address, "port": port,
                "verified": True, "tls_version": secured.version(),
                "cipher": secured.cipher()[0],
                "certificate_expires_utc": expiry.isoformat(),
                "whole_days_remaining": days,
                "note": "One verified handshake; not a full TLS cipher or "
                        "vulnerability scan. Certificate must match the IP.",
            }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("host")
    parser.add_argument("--port", type=port_number, default=443)
    add_authorization(parser)
    add_ca_file(parser)
    args = parser.parse_args()
    try:
        print(json.dumps(inspect(args.host, args.port, args.ca_file), indent=2))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(1, f"TLS Tea Spiller: {exc}\n")


if __name__ == "__main__":
    main()
