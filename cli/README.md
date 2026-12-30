# CyberDB CLI

The official command-line interface for CyberDatabase, developed by m4ckDev.

![Version](https://img.shields.io/badge/version-0.2.0-blue)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Tests](https://github.com/m4ckDev/CyberDatabase/actions/workflows/cyberdb-cli.yml/badge.svg)

## Overview

CyberDB provides a centralized terminal interface for cybersecurity
education, defensive security auditing, file integrity monitoring,
and SOC log analysis.

## Features

- System diagnostics
- Security resource discovery
- Cybersecurity learning catalog
- Training lab discovery
- Knowledge base search
- SHA-256 and SHA-512 hashing
- File integrity verification
- Directory integrity monitoring
- Windows security auditing
- Windows authentication log analysis
- Wazuh alert analysis
- JSON report exports
- No runtime third-party dependencies

## Requirements

- Python 3.10 or newer
- Git
- pip

## Installation

```bash
git clone https://github.com/m4ckDev/CyberDatabase.git
cd CyberDatabase
python -m pip install -e ./cli
```

## Quick Start

```bash
cyberdb --help
cyberdb doctor
cyberdb version
```

## Command Reference

| Command | Description |
|---|---|
| `cyberdb version` | Display current version |
| `cyberdb doctor` | System diagnostics |
| `cyberdb tools` | Browse security resources |
| `cyberdb labs` | Discover training labs |
| `cyberdb learn` | Browse educational resources |
| `cyberdb search` | Search the knowledge base |
| `cyberdb hash` | Generate and verify file hashes |
| `cyberdb baseline` | Monitor directory integrity |
| `cyberdb audit` | Audit Windows security settings |
| `cyberdb logs` | Analyze exported security logs |

## Knowledge Base

```bash
cyberdb learn
cyberdb search "Linux"
cyberdb search "Wazuh"
```

## File Integrity

```bash
cyberdb hash README.md
cyberdb hash README.md --algorithm sha512
cyberdb hash README.md --verify EXPECTED_HASH
```

## Directory Integrity Monitoring

Create a baseline:

```bash
cyberdb baseline create ./documents --output baseline.json
```

Verify a directory:

```bash
cyberdb baseline check ./documents --file baseline.json
```

Export an integrity report:

```bash
cyberdb baseline check ./documents --file baseline.json --report integrity-report.json
```

Detects added, modified, and deleted files.

Keep baseline files in a trusted location and reports outside
the monitored directory.

## System Security Audit

```bash
cyberdb audit
```

Currently supports Windows security status checks for:

- Windows Firewall profiles
- Microsoft Defender status
- Real-time protection
- Antivirus signature update information

The audit is read-only and does not modify security settings.

## SOC Log Analysis

### Windows Events

```bash
cyberdb logs windows-events.json --source windows
```

Supported authentication event IDs:

| Event ID | Description |
|---|---|
| 4624 | Successful logon |
| 4625 | Failed logon |
| 4740 | Account lockout |
| 4634 | Account logoff |

### Wazuh Alerts

```bash
cyberdb logs alerts.json --source wazuh
```

### JSON Reporting

```bash
cyberdb logs alerts.json --source wazuh --report soc-report.json
```

Supports JSON arrays and newline-delimited JSON.

## Repository Configuration

CyberDB automatically discovers the local CyberDatabase repository.
Alternatively, configure its location explicitly.

Windows PowerShell:

```powershell
$env:CYBERDB_ROOT = "$HOME\CyberDatabase"
```

Linux and macOS:

```bash
export CYBERDB_ROOT="$HOME/CyberDatabase"
```

## Exit Codes

| Code | Meaning |
|---|---|
| 0 | Command completed successfully |
| 1 | Integrity mismatch, detected changes, or operational error |
| 2 | Invalid command-line arguments |

Audit and log analysis completion does not indicate that a system
is secure or compliant.

## Testing

```bash
python -m unittest discover -s cli/tests -v
```

The v0.2.0 local test suite contains 38 tests.

GitHub Actions tests Windows, Linux, and macOS across
Python 3.10, 3.12, and 3.14.

## Current Limitations

- Requires access to a local CyberDatabase repository.
- System security auditing currently supports Windows only.
- SOC analysis processes exported JSON logs, not live streams.
- Log files are currently loaded into memory.
- Integrity baselines are not cryptographically signed.
- Existing report and baseline files are not overwritten.
- Cross-platform verification for v0.2.0 is pending CI.

## Roadmap

- [x] Core CLI
- [x] Repository discovery
- [x] Security resource catalog
- [x] Knowledge base search
- [x] File integrity monitoring
- [x] Windows security auditing
- [x] SOC log analysis
- [x] JSON reporting
- [ ] Docker packaging
- [ ] Cross-platform security auditing
- [ ] Large-file log processing
- [ ] Interactive dashboard
- [ ] Standalone package distribution

## Responsible Use

CyberDB supports cybersecurity education, defensive security,
and authorized security research.

Protect sensitive reports, logs, and integrity baselines.

## Maintainer

**m4ckDev**

- GitHub: https://github.com/m4ckDev
- Project: https://github.com/m4ckDev/CyberDatabase

[Changelog](CHANGELOG.md) | [Return to CyberDatabase](../README.md)