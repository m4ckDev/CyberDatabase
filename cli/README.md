# CyberDB CLI

Cross-platform security operations and cybersecurity learning tools
developed by m4ckDev.

![Version](https://img.shields.io/badge/version-0.3.0-blue)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![CLI Tests](https://github.com/m4ckDev/CyberDatabase/actions/workflows/cyberdb-cli.yml/badge.svg)
![Docker Tests](https://github.com/m4ckDev/CyberDatabase/actions/workflows/cyberdb-docker.yml/badge.svg)

## Features

- Interactive terminal security dashboard
- Docker and Docker Compose support
- Cross-platform security auditing
- System diagnostics
- Security resource and learning catalogs
- Knowledge base search
- SHA-256 and SHA-512 hashing
- File and directory integrity monitoring
- Windows authentication event analysis
- Wazuh alert analysis
- Streaming NDJSON log processing
- Structured JSON reporting
- No runtime third-party Python dependencies

## Native Installation

Requires Python 3.10 or later, Git, and pip.

```bash
git clone https://github.com/m4ckDev/CyberDatabase.git
cd CyberDatabase
python -m pip install -e ./cli
```

Launch the interactive dashboard:

```bash
cyberdb dashboard
```

## Docker Installation

Requires Docker with the Docker Compose plugin.

```bash
docker compose -f cli/compose.yaml build
docker compose -f cli/compose.yaml run --rm cyberdb dashboard
```

Run individual commands:

```bash
docker compose -f cli/compose.yaml run --rm cyberdb version
docker compose -f cli/compose.yaml run --rm cyberdb audit
docker compose -f cli/compose.yaml run --rm cyberdb hash README.md
```

### Container Security

- Non-root execution
- Read-only repository mount
- Read-only container filesystem
- Disabled runtime network access
- Dropped Linux capabilities
- Restricted privilege escalation
- Persistent report storage

Use `/repository` for repository inputs and `/reports` for
generated reports and baselines.

The container audits its Linux environment, not the host OS.
Docker Compose volumes persist reports after container exit.

## Command Reference

| Command | Description |
|---|---|
| `cyberdb dashboard` | Interactive security console |
| `cyberdb version` | Display version |
| `cyberdb doctor` | System diagnostics |
| `cyberdb tools` | Security resource catalog |
| `cyberdb labs` | Training lab catalog |
| `cyberdb learn` | Learning resources |
| `cyberdb search` | Knowledge base search |
| `cyberdb hash` | File hashing and verification |
| `cyberdb baseline` | Directory integrity monitoring |
| `cyberdb audit` | Local security configuration audit |
| `cyberdb logs` | SOC log analysis |

## File Integrity

```bash
cyberdb hash README.md
cyberdb hash README.md --algorithm sha512
cyberdb hash README.md --verify EXPECTED_HASH
```

## Directory Integrity Monitoring

```bash
cyberdb baseline create ./documents --output baseline.json
cyberdb baseline check ./documents --file baseline.json
cyberdb baseline check ./documents --file baseline.json --report integrity-report.json
```

Detects added, modified, and deleted files.

Store baselines securely and reports outside monitored directories.

## Cross-Platform Security Auditing

```bash
cyberdb audit
```

| Security control | Windows | Linux | macOS |
|---|---|---|---|
| Firewall-related status | Yes | Yes | Yes |
| Microsoft Defender | Yes | — | — |
| ASLR settings | — | Yes | — |
| Symlink/hardlink protection | — | Yes | — |
| Seccomp and NoNewPrivs | — | Yes | — |
| FileVault | — | — | Yes |
| Gatekeeper | — | — | Yes |
| System Integrity Protection | — | — | Yes |

Audits are read-only. Firewall service status on Linux does not
verify firewall rules. Unavailable checks are reported as UNKNOWN.

## SOC Log Analysis

### Windows Events

```bash
cyberdb logs windows-events.json --source windows
```

### Wazuh Alerts

```bash
cyberdb logs alerts.json --source wazuh
```

### JSON Reports

```bash
cyberdb logs alerts.json --source wazuh --report soc-report.json
```

NDJSON files are processed one event at a time, reducing memory
usage when analyzing large Wazuh alert files.

Standard JSON arrays and multiline JSON objects remain supported
but are loaded into memory.

## Repository Configuration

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

An audit or analysis completing successfully does not indicate
that the system is secure or compliant.

## Testing

```bash
python -m unittest discover -s cli/tests -v
```

Version 0.3.0 includes 67 automated tests, cross-platform
CI, native security audit smoke tests, and Docker CI.

Final release CLI and Docker CI verification passed.

## Current Limitations

- Resource discovery requires a local CyberDatabase repository.
- Security audits are informational, not compliance certifications.
- SOC analysis currently processes exported logs, not live streams.
- Integrity baselines are not cryptographically signed.
- Reports and baselines are not overwritten.
- Docker cannot audit host-specific security settings.

## Roadmap

- [x] Core CLI
- [x] Resource discovery
- [x] File integrity monitoring
- [x] Cross-platform security auditing
- [x] SOC log analysis
- [x] JSON reporting
- [x] Interactive terminal dashboard
- [x] Docker integration
- [x] Streaming NDJSON processing
- [ ] Interactive web portal
- [ ] Threat intelligence dashboard
- [ ] Standalone package distribution
- [ ] Expanded defensive security toolkits

## Responsible Use

CyberDB supports cybersecurity education, defensive security,
and authorized security research.

Protect sensitive logs, baselines, and security reports.

## Maintainer

**m4ckDev**

- GitHub: https://github.com/m4ckDev
- Project: https://github.com/m4ckDev/CyberDatabase

[Changelog](CHANGELOG.md) | [Return to CyberDatabase](../README.md)