\# CyberDB CLI Changelog

## v0.4.0 — Pending Release

### Added

- Apache 2.0 licensing and attribution for the original CLI.
- Security vulnerability disclosure and contribution policies.
- Enterprise deployment documentation.
- Automated SPDX SBOM generation.
- Container vulnerability assessments and critical/high security gate.
- Digest-pinned container base and scanner images.
- Controlled container update policy.
- SQLite threat intelligence database.
- Bulk IOC CSV imports and transaction rollback.
- MalwareBazaar hash metadata ingestion.
- Optional Windows Credential Manager support.
- Scheduled feed refresh configuration.
- Intelligence database statistics and refresh history.
- Wazuh IOC correlation engine.
- Local file hash intelligence assessment.
- Threat intelligence dashboard integration.

### Improved

- Migrated the container from Debian to patched Alpine.
- Reduced unnecessary runtime components.
- Added interactive dashboard result pauses.
- Added live file assessment progress and cancellation.
- Improved source attribution and operational data separation.

### Limitations

- Live Wazuh SOC verification remains pending.
- Expanded automated intelligence test coverage remains planned.
- Release signing and fully reproducible builds remain planned.

\## v0.3.0



\### Added



\- Docker image and Docker Compose integration.

\- Non-root, network-isolated container execution.

\- Interactive terminal security dashboard.

\- Responsive single-column and two-column layouts.

\- Terminal color support.

\- Interactive integrity baseline management.

\- Dashboard JSON reporting.

\- Linux security configuration auditing.

\- macOS security configuration auditing.

\- Native security audit smoke tests.

\- Dedicated Docker CI workflow.

\- Streaming NDJSON log analysis.



\### Improved



\- Large Wazuh log processing.

\- Memory efficiency during NDJSON analysis.

\- Malformed log error reporting.

\- Cross-platform security coverage.

\- Container deployment workflow.

\- Automated test coverage from 38 to 67 tests.

\- Installation and command documentation.



\## v0.2.0



\### Added



\- Configurable repository discovery using CYBERDB\_ROOT.

\- SHA-256 and SHA-512 file hashing.

\- File integrity verification with exit codes.

\- Directory integrity baseline creation.

\- Added, modified, and deleted file detection.

\- Timestamped JSON integrity reports.

\- Windows Firewall and Microsoft Defender status auditing.

\- Windows authentication event analysis.

\- Wazuh alert severity analysis.

\- SOC JSON report exports.

\- Baseline and report overwrite protection.

\- Expanded automated test suite from 7 to 38 tests.



\### Improved



\- Repository discovery outside the project directory.

\- CLI error handling.

\- Numerical Wazuh severity sorting.

\- Command documentation.

\- Security reporting.



\## v0.1.0 — Initial Release



\### Added



\- Core Python CLI framework.

\- System diagnostics.

\- Security resource catalog.

\- Training lab discovery.

\- Learning catalog.

\- Knowledge base search.

\- Seven automated tests.

\- Cross-platform GitHub Actions workflow.

\- Installation documentation.

