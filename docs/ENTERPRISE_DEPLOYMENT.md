# CyberDB Enterprise Deployment Guide

## Deployment Model

CyberDB is a self-hosted defensive security toolkit.
Organizations retain control of their operational data.

## Recommended Architecture

- Dedicated internal host or approved container runtime.
- Authorized endpoint and SOC telemetry exports.
- Local SQLite threat intelligence database.
- Approved intelligence feed subscriptions.
- Enterprise secrets manager or supported OS credential storage.
- Restricted report and evidence storage.

## Pre-Deployment Review

- Review CyberDB source code and component licenses.
- Review the applicable SBOM and vulnerability assessment.
- Verify release checksums and source commit information.
- Confirm compatibility with internal security requirements.
- Validate supported use cases in a staging environment.

## Native Deployment

```bash
git clone https://github.com/m4ckDev/CyberDatabase.git
cd CyberDatabase
git checkout v0.4.0
python -m pip install -e ./cli
```

## Isolated Container Deployment

```bash
docker compose -f cli/compose.yaml build
docker compose -f cli/compose.yaml run --rm cyberdb dashboard
```

The default Compose configuration disables runtime networking,
drops Linux capabilities, uses non-root execution, and mounts
the repository read-only.

## Intelligence Database

Store operational databases outside the public source repository.

Restrict filesystem access to authorized analysts and service accounts.
Use organization-managed encrypted storage where required.

## Feed Credentials

Use Windows Credential Manager on supported native installations
or inject CYBERDB_MALWAREBAZAAR_KEY using an approved secrets manager.

Do not embed credentials in source code, scheduled-task arguments,
Docker images, or public configuration files.

## Intelligence Updates

Schedule a single controlled refresh instance.

CyberDB enforces a one-hour minimum refresh interval.
The current provider integration retrieves recent hash metadata,
not a comprehensive historical intelligence feed.

## Reporting and Retention

Store reports centrally according to organizational access,
classification, and retention requirements.

Treat operational indicators, filenames, hashes, and alerts
as potentially sensitive information.

## Supply Chain and Updates

Follow CONTAINER_UPDATE_POLICY.md.

Review the SBOM, vulnerability findings, image identifiers,
and artifact checksums associated with the exact approved build.

## Operational Boundaries

CyberDB complements existing SIEM, EDR, and incident response tools.
It does not replace them.

Indicator matches require analyst investigation.
No-match results do not guarantee a file or system is safe.

## Readiness Statement

CyberDB provides enterprise-oriented foundations, not a formal
enterprise security certification.

Independent security review, production validation, expanded
test coverage, release signing, and organization-specific
risk assessment remain necessary.
