# CyberDB CLI

The official command-line interface for CyberDatabase, developed by m4ckDev.

![Version](https://img.shields.io/badge/version-0.1.0-blue)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Tests](https://github.com/m4ckDev/CyberDatabase/actions/workflows/cyberdb-cli.yml/badge.svg)

## Overview

CyberDB CLI provides a centralized terminal interface for exploring
CyberDatabase resources, educational material, training labs,
and security documentation.

## Features

- System and dependency diagnostics
- Security resource discovery
- Training lab catalog
- Cybersecurity learning catalog
- Local knowledge base search
- Cross-platform design
- No runtime third-party dependencies
- Automated testing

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
```

## Available Commands

| Command | Description |
|---|---|
| `cyberdb --help` | Display help |
| `cyberdb version` | Display current version |
| `cyberdb doctor` | Check system dependencies |
| `cyberdb tools` | Browse security resources |
| `cyberdb labs` | Discover training labs |
| `cyberdb learn` | Browse educational resources |
| `cyberdb search "Linux"` | Search the knowledge base |

## Usage Examples

### System Diagnostics

```bash
cyberdb doctor
```

### Learning Resources

```bash
cyberdb learn
```

### Knowledge Base Search

```bash
cyberdb search "Wazuh"
cyberdb search "Linux"
cyberdb search "CompTIA"
```

### Security and Lab Catalogs

```bash
cyberdb tools
cyberdb labs
```

## Project Structure

```text
cli/
├── README.md
├── pyproject.toml
├── src/
│   └── cyberdb/
│       ├── __init__.py
│       ├── cli.py
│       ├── catalog.py
│       ├── doctor.py
│       ├── paths.py
│       └── search.py
└── tests/
    └── test_cli.py
```

## Testing

Run the automated test suite from the CyberDatabase repository root:

```bash
python -m unittest discover -s cli/tests -v
```

GitHub Actions is configured to test Windows, Linux, and macOS
across Python 3.10, 3.12, and 3.14.

## Current Limitations

- Requires an editable installation from the repository.
- Cross-platform compatibility is pending CI verification.
- Catalog commands discover resources rather than execute tools.
- Search currently covers selected educational directories.

## Roadmap

- [x] Core CLI framework
- [x] System diagnostics
- [x] Learning catalog
- [x] Security resource catalog
- [x] Knowledge base search
- [x] Training lab discovery
- [x] Automated tests
- [x] GitHub Actions configuration
- [ ] Configurable repository location
- [ ] Improved search filters
- [ ] JSON output support
- [ ] Interactive navigation
- [ ] Standalone package distribution

## Contributing

Contributions, feature requests, documentation improvements,
and bug reports are welcome.

## Responsible Use

CyberDB supports cybersecurity education, defensive security,
and authorized security research.

## Maintainer

**m4ckDev**

- GitHub: https://github.com/m4ckDev
- Project: https://github.com/m4ckDev/CyberDatabase

[Return to CyberDatabase](../README.md)