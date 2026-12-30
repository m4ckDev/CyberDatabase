# Console, Context & Datastore

## Prompt context

```text
msf6 >
msf6 auxiliary(scanner/http/title) >
```

The first prompt is the framework console. The second indicates a selected module. Commands and option visibility depend on context.

## Module inspection

```text
search type:auxiliary http title
use auxiliary/scanner/http/title
info
show options
show advanced
set
back
```

`info` displays purpose, authors, references, options and other available metadata. `info -d` opens or generates extended documentation where supported. Search indexes can differ across releases; use the exact returned module path.

## Datastore glossary

| Option | Meaning | Review |
|---|---|---|
| RHOST / RHOSTS | Remote host or host set | Exact authorized target |
| RPORT | Remote service port | Confirm actual port |
| SSL | Whether to use TLS | Match service configuration |
| TARGETURI | Application path | Verify locally |
| VHOST | HTTP virtual host | Match authorized application |
| THREADS | Concurrent workers | Use minimal concurrency |
| VERBOSE | More console detail | Avoid collecting secrets |
| TARGET | Module target profile | Inspect metadata |
| PAYLOAD | Code associated with an exploit | Understand concept and impact |
| LHOST / LPORT | Local endpoint for applicable payloads | Document network boundaries; no callback example provided |

Options are module-dependent. The presence of an option does not prove that a particular target is supported.

## Scope controls

`set` affects current module context; `setg` creates global values that may influence subsequently selected modules. Prefer module-local settings for lab targets. Use `get`, `getg`, and `show options` to inspect effective configuration. Clear stale global targets using `unsetg RHOSTS` and `unsetg RHOST` where relevant.

## Reading output

- `[*]`: status or progress.
- `[+]`: positive observation reported by module.
- `[-]`: error or negative result.
- `[!]`: warning.

A positive message is not automatically a confirmed vulnerability. Read the actual result and evidence. Confirm what success means in module documentation.

Source: https://docs.metasploit.com/docs/using-metasploit/basics/how-to-use-a-metasploit-module-appropriately.html
