# Database & Workspaces

A Metasploit workspace groups assessment records. It is a logical organization feature, not a network boundary or independent access-control policy.

## Connection and organization

```text
db_status
workspace
workspace -a lab-training
workspace lab-training
hosts
services
vulns
notes
```

Use one workspace per lab or assessment. Check the selected workspace before importing or exporting. Avoid deleting workspaces until required evidence is backed up.

## Import existing evidence

```text
db_import /absolute/path/to/authorized-scan.xml
hosts
services
```

Use an XML file from a scan you already performed within scope. Importing existing data is not the same as performing a scan. An imported service or vulnerability may be stale or inaccurate.

## Export

```text
db_export -h
db_export -f xml /absolute/path/to/lab-export.xml
```

Check supported formats using help; release differences exist. Exports may contain internal hostnames, network details and sensitive assessment records. Store outside the repository and sanitize before sharing.

## Data quality

| Record | Validation question |
|---|---|
| Host | Is it in scope and current? |
| Service | Was the port and protocol confirmed? |
| Vulnerability | What evidence supports the classification? |
| Note | Who recorded it and when? |
| Export | Does it correspond to the correct workspace? |

## Troubleshooting

If the database is disconnected, check PostgreSQL service status, installation-specific database configuration, and framework logs. Do not reset the database as a first troubleshooting step. Back up before migration.

## Evidence retention

Store original scan XML read-only, hash it using SHA-256, and maintain a sanitized derivative for reporting. Record the import and export timestamps and use consistent naming. Never commit live secrets, credential records, session artifacts or private keys.

Reference: https://docs.metasploit.com/
