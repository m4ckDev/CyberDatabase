# Common Errors & Troubleshooting

| Symptom | Possible cause | First safe check |
|---|---|---|
| msfconsole not found | Not installed or PATH incorrect | command -v msfconsole |
| Database disconnected | PostgreSQL or configuration issue | db_status; check service status |
| No modules match | Wrong search term or version | search -h; version |
| Invalid option | Option not supported in context | show options; info |
| Missing required option | Incomplete datastore | show options |
| Connection refused | No listener or service unavailable | Inspect target's local service status |
| Timeout | Firewall, route, wrong address, slow service | Confirm topology and scope |
| TLS handshake error | Wrong protocol or certificate/configuration issue | Confirm SSL setting and service |
| HTTP 401 / 403 | Authentication/access policy | Verify intended access from local admin interface |
| HTTP 404 | Incorrect path or virtual host | Confirm app configuration |
| Check unsupported | No check implemented | Read module documentation |
| No database records | Wrong workspace, disconnected DB or no import | workspace; db_status |
| Resource file not found | Working directory/path issue | Verify absolute file path |
| Permission denied | File or account access issue | Check ownership and required permissions |

## Kali local diagnostics

```bash
ip -br addr
ip route
ss -lnt
systemctl status postgresql
df -h
```

These inspect the local machine. Do not modify firewall rules or disable protections merely to make a test work.

## Windows local diagnostics

```powershell
Get-NetIPConfiguration
Get-NetTCPConnection -State Listen
Get-Service
```

## Troubleshooting discipline

1. Preserve the exact error and framework version.
2. Confirm current module and datastore.
3. Check the owned target's local service state.
4. Verify the intended network path and protocol.
5. Change one variable at a time.
6. Record the fix and repeat only the minimal authorized check.

If a module check fails or a session is absent, do not infer vulnerability status from that alone. Never force an intrusive test simply because a preliminary check was negative.
