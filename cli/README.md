# CyberDB CLI

Open-source, cross-platform security operations and threat intelligence toolkit.

![Version](https://img.shields.io/badge/version-0.4.0-blue)
![License](https://img.shields.io/badge/License-Apache_2.0-blue)
![CLI Tests](https://github.com/m4ckDev/CyberDatabase/actions/workflows/cyberdb-cli.yml/badge.svg)
![Docker Tests](https://github.com/m4ckDev/CyberDatabase/actions/workflows/cyberdb-docker.yml/badge.svg)
![Supply Chain](https://github.com/m4ckDev/CyberDatabase/actions/workflows/cyberdb-sbom.yml/badge.svg)

## Overview

CyberDB provides self-hosted defensive security utilities for SOC analysts,
incident responders, IT administrators, and cybersecurity professionals.

## Features

- Interactive terminal security dashboard
- Cross-platform security auditing
- Hardened Alpine Docker container
- File and directory integrity assessment
- Windows and Wazuh SOC log analysis
- Streaming NDJSON processing
- SQLite threat intelligence database
- Bulk IOC imports
- MalwareBazaar hash metadata integration
- Windows Credential Manager integration
- Scheduled intelligence refresh support
- Wazuh IOC correlation
- Local file hash intelligence assessment
- Structured JSON reporting
- SPDX SBOM generation
- Automated container vulnerability assessment

## Native Installation

```bash
git clone https://github.com/m4ckDev/CyberDatabase.git
cd CyberDatabase
python -m pip install -e ./cli
cyberdb dashboard
```

Optional Windows credential storage:

```powershell
python -m pip install -e "./cli[credentials]"
```

The default installation has no mandatory third-party Python runtime
dependencies. Credential storage uses an optional dependency.

## Docker Deployment

```bash
docker compose -f cli/compose.yaml build
docker compose -f cli/compose.yaml run --rm cyberdb dashboard
```

The default container configuration is non-root, read-only,
network-isolated, and uses a persistent reports volume.

Online threat feed refreshes are performed separately from offline
container analysis.

## Command Reference

| Command | Description |
|---|---|
| cyberdb dashboard | Interactive security operations console |
| cyberdb version | Display current version |
| cyberdb doctor | System diagnostics |
| cyberdb tools | Security resource catalog |
| cyberdb labs | Training lab catalog |
| cyberdb learn | Learning resources |
| cyberdb search | Knowledge base search |
| cyberdb hash | File hashing and verification |
| cyberdb baseline | Directory integrity monitoring |
| cyberdb audit | Cross-platform security auditing |
| cyberdb logs | Windows and Wazuh log analysis |
| cyberdb intel | Threat intelligence operations |

## Threat Intelligence

Create an operational intelligence database outside the repository.

Windows PowerShell:

```powershell
$intelDir = Join-Path $env:LOCALAPPDATA "CyberDB"
New-Item -ItemType Directory -Force $intelDir
$intelDb = Join-Path $intelDir "intel.sqlite3"

cyberdb intel --db $intelDb init
```

### Intelligence Commands

| Subcommand | Description |
|---|---|
| init | Initialize a SQLite database |
| status | Display intelligence statistics |
| add | Add an approved indicator |
| list | List stored indicators |
| lookup | Perform exact indicator lookup |
| import | Import a CSV indicator dataset |
| refresh | Refresh MalwareBazaar hash metadata |
| key-store | Store a feed key in Windows Credential Manager |
| correlate | Correlate imported Wazuh alerts |
| scan-files | Compare local file hashes with stored indicators |

### Feed Configuration

Store a MalwareBazaar API key securely on supported Windows installations:

```powershell
cyberdb intel --db $intelDb key-store
cyberdb intel --db $intelDb refresh
cyberdb intel --db $intelDb status
```

Other environments can inject CYBERDB_MALWAREBAZAAR_KEY using
their approved secrets manager.

Feed refreshes retrieve recent hash metadata only. Malware samples
are not downloaded.

Organizations must verify provider licensing and usage terms.

### Local File Intelligence

```powershell
cyberdb intel --db $intelDb scan-files "$HOME/Downloads"
```

Recursive assessment is optional.

Files are hashed locally and compared with approved SHA-256 indicators.
The tool does not execute, upload, quarantine, or delete files.

A missing match is not evidence that a file is safe.

### Wazuh Correlation

```powershell
cyberdb intel --db $intelDb correlate "$intelDir/wazuh-alerts.json" --report "$intelDir/correlation.json"
```

Provide an authorized Wazuh JSON or NDJSON alert export.

Correlation uses supported IP, domain, and SHA-256 fields.
Matches require analyst review.

## Security and Supply Chain

- Apache 2.0 licensing for original CyberDB CLI software
- Digest-pinned container base and vulnerability scanner images
- Automated SPDX SBOM generation
- Container vulnerability assessment
- Critical and high-severity vulnerability gate
- Artifact checksums and build metadata
- Controlled container update process

## Validation

The existing regression suite contains 67 automated tests.

New intelligence features have been exercised during local operation.
Expanded automated coverage for these features remains in progress.

Final v0.4.0 release CI verification is pending.

## Limitations

- Local file matching is not a replacement for antivirus or EDR.
- Security auditing does not establish regulatory compliance.
- Feed updates are limited to recent provider metadata.
- Intelligence databases and reports are not encrypted by CyberDB.
- Native secure credential storage currently supports Windows.
- Docker intelligence storage is separate from native storage.
- The Wazuh correlation engine awaits end-to-end live SOC validation.
- Release artifact signing and fully reproducible builds remain planned.

## Documentation

- [Enterprise Deployment](../docs/ENTERPRISE_DEPLOYMENT.md)
- [Container Update Policy](../docs/CONTAINER_UPDATE_POLICY.md)
- [Security Policy](../SECURITY.md)
- [Contribution Guidelines](../CONTRIBUTING.md)
- [Changelog](CHANGELOG.md)
- [License](LICENSE)
- [Notice](NOTICE)

## Maintainer

[m4ckDev](https://github.com/m4ckDev)
