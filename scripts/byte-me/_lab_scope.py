"""Shared input validation for the Byte-Me lab recon tools."""

import argparse
import http.client
import ipaddress
import ssl
from urllib.parse import urlsplit

LAB_NETWORKS = tuple(ipaddress.ip_network(n) for n in (
    "127.0.0.0/8", "10.0.0.0/8", "172.16.0.0/12",
    "192.168.0.0/16", "::1/128", "fc00::/7",
))
TIMEOUT = 3.0


def lab_address(value):
    """Accept literal loopback/private lab addresses; never resolve DNS."""
    if value.lower() == "localhost":
        return "127.0.0.1"
    try:
        address = ipaddress.ip_address(value)
    except ValueError as exc:
        raise ValueError("Use localhost or a literal private lab IP.") from exc
    if not any(address in network for network in LAB_NETWORKS):
        raise ValueError("Only loopback and private lab IPs are accepted.")
    return str(address)


def lab_url(value):
    parsed = urlsplit(value)
    if (parsed.scheme not in ("http", "https") or not parsed.hostname
            or parsed.username is not None or parsed.password is not None
            or parsed.query or parsed.fragment):
        raise ValueError("Use an HTTP(S) lab URL without credentials, query or fragment.")
    address = lab_address(parsed.hostname)
    port = parsed.port
    if port is None:
        port = 443 if parsed.scheme == "https" else 80
    if not 1 <= port <= 65535:
        raise ValueError("Port must be between 1 and 65535.")
    path = parsed.path or "/"
    if any(ord(c) < 33 or ord(c) == 127 for c in path):
        raise ValueError("Path must not contain spaces or control characters.")
    return parsed.scheme, address, port, path


def add_authorization(parser):
    parser.add_argument("--authorized", required=True, action="store_true",
                        help="Confirm that this single lab target is authorized.")


def add_ca_file(parser):
    parser.add_argument("--ca-file", help="Trusted lab CA PEM file for HTTPS.")


def port_number(value):
    try:
        port = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("Port must be an integer.") from exc
    if not 1 <= port <= 65535:
        raise argparse.ArgumentTypeError("Port must be between 1 and 65535.")
    return port


def fetch_once(target, method, path_override=None, ca_file=None, max_body=0):
    """One direct request; no redirects, authentication, proxies or retries."""
    scheme, address, port, path = lab_url(target)
    if scheme == "https":
        context = ssl.create_default_context(cafile=ca_file)
        connection = http.client.HTTPSConnection(address, port, timeout=TIMEOUT,
                                                 context=context)
    else:
        connection = http.client.HTTPConnection(address, port, timeout=TIMEOUT)
    try:
        connection.request(method, path_override or path,
                           headers={"User-Agent": "Byte-Me-Lab/1.0",
                                    "Connection": "close"})
        response = connection.getresponse()
        headers = response.getheaders()
        body = response.read(max_body + 1) if max_body else b""
        return response.status, headers, body
    finally:
        connection.close()
