#!/usr/bin/env python3
"""One-request HTTP header reconnaissance for an authorized lab."""

import argparse
import json
from _lab_scope import add_authorization, add_ca_file, fetch_once

SECURITY_HEADERS = (
    "content-security-policy", "strict-transport-security",
    "x-content-type-options", "x-frame-options", "referrer-policy",
    "permissions-policy",
)


def inspect(target, ca_file=None):
    status, headers, _ = fetch_once(target, "HEAD", ca_file=ca_file)
    names = {name.lower() for name, _ in headers}
    # Only expose nonsensitive server-identification fields, never cookies.
    identification = {name.lower(): value[:200] for name, value in headers
                      if name.lower() in ("server", "x-powered-by")}
    return {
        "http_status": status,
        "identification": identification,
        "headers_present": {name: name in names for name in SECURITY_HEADERS},
        "note": "Header presence or absence alone does not prove a vulnerability; "
                "some headers are context-dependent. Redirects are not followed.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", help="HTTP(S) URL using a private lab IP or localhost.")
    add_authorization(parser)
    add_ca_file(parser)
    args = parser.parse_args()
    try:
        print(json.dumps(inspect(args.url, args.ca_file), indent=2))
    except (OSError, ValueError, RuntimeError) as exc:
        parser.exit(1, f"Header Hooligan: {exc}\n")
    except Exception as exc:
        parser.exit(1, f"Header Hooligan: request failed ({type(exc).__name__})\n")


if __name__ == "__main__":
    main()
