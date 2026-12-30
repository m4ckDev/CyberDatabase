# Auxiliary Modules — Controlled Inventory

Auxiliary modules vary greatly. This guide uses benign service identification rather than credential attacks, fuzzing or intrusive vulnerability triggers.

## Local HTTP title exercise

In a Kali terminal, create an isolated harmless directory:

```bash
mkdir -p ~/msf-training-http
printf '<html><head><title>MSF Local Training</title></head><body>Training fixture</body></html>\n' > ~/msf-training-http/index.html
python3 -m http.server 8000 --bind 127.0.0.1 --directory ~/msf-training-http
```

Keep that terminal open. In a separate terminal start `msfconsole`. In MSF:

```text
use auxiliary/scanner/http/title
set RHOSTS 127.0.0.1
set RPORT 8000
set SSL false
show options
run
back
```

Expected: a response describing the training page and its title. The precise formatting is version-dependent. Stop the Python server using Ctrl+C after collecting evidence.

## SMB inventory

`auxiliary/scanner/smb/smb_version` is an example of a protocol identification module. Inspect without executing:

```text
info auxiliary/scanner/smb/smb_version
```

SMB (Server Message Block) supports file sharing and related services; TCP 445 is a common direct-hosted SMB port. Version negotiation alone does not confirm exploitability. Verify SMB dialects and signing settings from the owned Windows server's administration tools.

## Interpreting HTTP observations

| Observation | Interpretation |
|---|---|
| 200 | Request succeeded; not proof of exploitation |
| 301 / 302 | Redirect; inspect expected application routing |
| 401 | Authentication required |
| 403 | Access denied; policy may be functioning |
| 404 | Resource not found at requested path |
| 500 | Server error; not proof of vulnerability |
| Timeout | No timely response; cause uncertain |

Use low-rate, single-host tests. Never infer that a server banner alone accurately describes the installed patch level. For remote inventory, inspect module side effects and confirm the exact scope first.

Sources: https://docs.metasploit.com/docs/pentesting/metasploit-guide-http.html and https://docs.metasploit.com/docs/pentesting/metasploit-guide-smb.html
