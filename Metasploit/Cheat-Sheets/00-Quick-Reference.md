# Metasploit Quick Reference

## Launch and navigate

| Command | Purpose |
|---|---|
| `msfconsole` | Open the console from a system shell |
| `msfconsole -h` | Display launcher flags |
| `help` or `?` | Display commands for current context |
| `version` | Display installed framework version |
| `banner` | Show framework banner |
| `history` | Review previous commands |
| `search type:auxiliary http title` | Search module metadata |
| `info auxiliary/scanner/http/title` | Read module details |
| `use auxiliary/scanner/http/title` | Select module |
| `show options` | Display basic module settings |
| `show advanced` | Display advanced settings |
| `show targets` | Display supported targets, if applicable |
| `show payloads` | List compatible payload metadata, if applicable |
| `set` | Inspect datastore values |
| `get RHOSTS` | Inspect a named option |
| `set RHOSTS 127.0.0.1` | Set a local demonstration target |
| `unset RHOSTS` | Clear a module option |
| `getg RHOSTS` | Inspect a global option |
| `unsetg RHOSTS` | Clear a global option |
| `back` | Leave module context |
| `exit` | Close console |

## Data and monitoring

| Command | Purpose |
|---|---|
| `db_status` | Database connection status |
| `workspace` | List workspaces |
| `workspace -a training` | Create a workspace |
| `workspace training` | Select a workspace |
| `hosts` | Review known hosts |
| `services` | Review recorded services |
| `vulns` | Review recorded findings |
| `notes` | Review database notes |
| `db_import lab-scan.xml` | Import an existing authorized scan |
| `db_export -f xml lab-export.xml` | Export current workspace data |
| `spool lab-console.log` | Capture console output |
| `spool off` | Stop recording |
| `jobs` | List background jobs |
| `sessions -l` | List session metadata |
| `resource local-inventory.rc` | Execute a previously reviewed resource file |

Use each command's help for version-specific arguments. Do not record credentials or sensitive response bodies in shared files.

## Minimal local inventory example

Start a harmless local HTTP server with an empty document root (see Auxiliary Scanners). Then in MSF:

```text
use auxiliary/scanner/http/title
set RHOSTS 127.0.0.1
set RPORT 8000
set SSL false
show options
run
back
```

Expected: HTTP response/title information, not proof of a vulnerability. Do not reuse a module's target settings without reviewing scope.

## Before running any module

Confirm target ownership, module side effects, exact host, expected service, option values, logging, snapshot and rollback. Not all auxiliary modules or checks are non-destructive.

Source: https://docs.metasploit.com/docs/using-metasploit/basics/using-metasploit.html
