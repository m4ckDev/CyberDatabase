#!/usr/bin/env python3
"""Inspect the public robots.txt of one authorized lab application."""

import argparse
import json
from _lab_scope import add_authorization, add_ca_file, fetch_once

BODY_LIMIT = 32768
INTERESTING = {"user-agent", "allow", "disallow", "sitemap"}


def inspect(target, ca_file=None):
    status, _, body = fetch_once(target, "GET", path_override="/robots.txt",
                                 ca_file=ca_file, max_body=BODY_LIMIT)
    directives = []
    if status == 200:
        for line in body[:BODY_LIMIT].decode("utf-8", errors="replace").splitlines():
            pair = line.split("#", 1)[0].partition(":")
            key = pair[0].strip().lower()
            if pair[1] and key in INTERESTING:
                directives.append({"directive": key, "value": pair[2].strip()[:500]})
                if len(directives) >= 100:
                    break
    return {
        "http_status": status,
        "directives": directives,
        "body_truncated": len(body) > BODY_LIMIT,
        "directive_limit_reached": len(directives) == 100,
        "note": "Robots directives are clues, not access controls or proof of "
                "sensitive content. No discovered paths are visited.",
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
        parser.exit(1, f"Robots Raccoon: {exc}\n")
    except Exception as exc:
        parser.exit(1, f"Robots Raccoon: request failed ({type(exc).__name__})\n")


if __name__ == "__main__":
    main()
