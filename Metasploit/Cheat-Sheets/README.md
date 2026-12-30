# Metasploit Framework Cheat Sheets

A structured reference for Metasploit Framework (MSF), authorized security assessment, isolated lab validation, defensive analysis, and reproducible research.

**Maintainer:** [m4ckDev](https://github.com/m4ckDev)  
**Scope:** Owned or explicitly authorized laboratory systems  
**Revision:** 1.0 | December 2026

## Navigation

| Guide | Contents |
|---|---|
| [Quick Reference](00-Quick-Reference.md) | Everyday console commands and workflow |
| [Setup & Environment](01-Fundamentals/Setup-and-Environment.md) | Installation, PostgreSQL, network isolation |
| [Console & Datastore](01-Fundamentals/Console-and-Datastore.md) | Module context, search, options, scope |
| [Module Taxonomy & CVE Research](02-Modules/Module-Selection-and-CVE-Research.md) | Module types, ranking, target metadata, research |
| [Auxiliary Modules](02-Modules/Auxiliary-Scanners.md) | Safe HTTP and SMB inventory |
| [Checks & Validation](02-Modules/Check-Codes-and-Validation.md) | Evidence thresholds and patch validation |
| [Payloads & Sessions](03-Architecture/Payloads-and-Sessions.md) | Concepts and session lifecycle |
| [Database & Workspaces](04-Data/Database-and-Workspaces.md) | Inventory, import, export |
| [Resource Files](04-Data/Resource-Files-and-Logging.md) | Repeatable local demonstrations and logging |
| [Defensive Analysis](05-Defensive/Detection-and-Telemetry.md) | SOC telemetry, correlation, false positives |
| [Troubleshooting](06-Troubleshooting/Common-Errors.md) | Connection, module, database, TLS problems |
| [Lab Playbook](07-Labs/Authorized-Lab-Playbook.md) | Reproducible practice and evidence checklist |
| [Finding Template](07-Labs/Finding-Template.md) | Standardized research records |
| [Glossary](08-References/Glossary-and-Resources.md) | Terminology and primary documentation |

## Recommended learning order

1. Install the framework and confirm the database connection.
2. Learn console context and read module documentation.
3. Inventory a single approved lab service.
4. Correlate observations with official vulnerability and patch records.
5. Preserve evidence and validate defensive telemetry.
6. Record results, limitations, remediation and retest.

## Scope and limitations

Commands are written for the Metasploit Framework console unless marked as a system shell. Examples use localhost or a designated owned lab asset. Module availability and option names vary by release; inspect built-in help and module metadata first. These examples are reference material, not evidence that a module was executed in this repository.

No production systems, indiscriminate scanning, credential collection, persistence, evasion or destructive activity is part of this guide. Operational exploit chains and weaponized payload recipes are not included. Keep exported inventory and logs private; never commit secrets.

[Official Metasploit documentation](https://docs.metasploit.com/)
