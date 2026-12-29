# Resource Files & Logging

Resource files (.rc) contain console commands for repeatable tasks. Review every line before running: resource files can automate actions and may contain executable Ruby. Do not run untrusted resource files.

## Local inventory example

Save the following as local-inventory.rc. It assumes the benign HTTP server in the Auxiliary Scanners guide is listening on loopback port 8000.

```text
version
db_status
use auxiliary/scanner/http/title
set RHOSTS 127.0.0.1
set RPORT 8000
set SSL false
show options
run
back
```

Run within the console with:

```text
resource local-inventory.rc
```

The path is relative to the console's working directory. Do not replace the loopback target with an unreviewed range.

## Logging

```text
spool /absolute/path/to/local-inventory.log
version
db_status
spool off
```

Choose an existing private output directory. Console spooling records displayed text, not necessarily full packets or server-side telemetry. Avoid logging secrets; review output before sharing.

## Recommended evidence layout

```text
lab-evidence/
  inventory/
  console/
  screenshots/
  network/
  endpoint/
  notes/
  remediation/
```

Keep raw evidence separate from summaries. Name artifacts with target alias, operation and date. Do not put sensitive evidence into a public Git repository.

## Hash an evidence file

Kali terminal:

```bash
sha256sum local-inventory.log
```

Windows PowerShell:

```powershell
Get-FileHash .\local-inventory.log -Algorithm SHA256
```

A hash supports integrity checking; it does not prove the contents are accurate. Preserve original bytes and keep hashes in an evidence manifest.

## Automation review checklist

Check for hardcoded secrets, out-of-scope targets, destructive options, automatic payload execution and external downloads. Prefer manually reviewed read-only inventory tasks. Resource scripts are not a substitute for scope enforcement.
