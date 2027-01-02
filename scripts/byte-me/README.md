# BYTE-ME

> BUILD. BREAK. DOMINATE.

Welcome to the questionable corner of CyberDatabase.

A collection of cybersecurity scripts powered by caffeine,
curiosity, poor naming conventions, and an unhealthy
relationship with the terminal.

```text
root@byte-me:~# whoami
professional disappointment

root@byte-me:~# sudo fix_everything
Permission denied.
```

## The Arsenal

Expect scripts with ridiculous names and surprisingly useful
functionality.

- Network diagnostics
- Security automation
- Reconnaissance
- Defensive security utilities
- Homelab experiments
- Whatever gets coded at 0300

## Lab Recon Pack

Four tiny tools for the reconnaissance phase of an authorized penetration test. Python 3.10+
and the standard library are enough; no root access or extra Python packages required.

| Script | What it does |
| --- | --- |
| `header_hooligan.py` | One HTTP HEAD request to inspect response status, selected server identifiers, and security-header presence. |
| `robots_raccoon.py` | Reads one `/robots.txt` file and extracts public crawler directives without following the discovered paths. |
| `banner_bandit.py` | Connects to one TCP port and reads up to 256 bytes of a server-initiated banner. Sends no application payload. |
| `tls_tea_spiller.py` | Performs one verified TLS handshake and reports negotiated protocol, cipher, and certificate expiry. |

Run from the repository root, replacing the **example loopback ports** with ports for your own lab services:

```bash
python3 scripts/byte-me/header_hooligan.py http://127.0.0.1:8000/ --authorized
python3 scripts/byte-me/robots_raccoon.py http://127.0.0.1:8000/ --authorized
python3 scripts/byte-me/banner_bandit.py 127.0.0.1 22 --authorized
python3 scripts/byte-me/tls_tea_spiller.py 127.0.0.1 --port 443 --authorized
```

### Scope and limitations

- These four tools accept explicit loopback or private lab IP addresses only (including IPv6 ULA).
  Hostnames other than `localhost`, public IPs, and bulk targets are rejected.
- `--authorized` confirms you own the target or have explicit permission to assess it.
- No credential submission, brute force, exploit payloads, redirect following, or multi-host scanning.
- TLS certificate and identity verification remain enabled. The optional `--ca-file` accepts a trusted lab CA PEM file.
  The service certificate must match its IP address.
- Output is JSON for easy lab evidence collection. Review and redact reports before publishing.
- These observations are leads for further authorized assessment, not confirmed vulnerabilities.
- HTTP HEAD support, virtual hosting, and silent services may limit findings.

### Local tests

```bash
python3 -m unittest discover -s scripts/byte-me/tests -p 'test_lab_recon.py' -v
```

The tests use local HTTP and TCP fixtures plus a temporary TLS certificate when the OpenSSL CLI
is installed. No external network targets are contacted.

## Rules of Engagement

- Hack responsibly.
- Test only authorized systems.
- Never commit credentials.
- Read the source before running it.
- Blame DNS until proven otherwise.

## System Requirements

- Linux
- Python
- A terminal
- Caffeine
- Questionable humor
- At least two functioning brain cells

## Disclaimer

Funny names. Serious code.

If something breaks, congratulations. You have discovered
an opportunity to learn.

---

**Stay curious. Stay dangerous to bugs. BYTE ME.**

— m4ckDev
