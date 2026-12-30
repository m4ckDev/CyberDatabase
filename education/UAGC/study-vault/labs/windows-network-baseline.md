# Windows network baseline

**Scope:** A personal Windows computer you own or are permitted to inspect. This exercise reads local configuration only; it does not probe another host.

1. Run `Get-NetIPConfiguration` in PowerShell. Identify the active adapter and whether it has an address, gateway, and DNS servers.
2. Run `Get-NetTCPConnection -State Listen | Select-Object LocalAddress, LocalPort, OwningProcess`. Identify which entries are loopback-only and which are bound more broadly. A listening socket does not by itself prove external reachability.
3. Write a two-line baseline using placeholders for real addresses and account identifiers. Record one follow-up question.

**Cleanup:** No configuration changes were made. Do not commit raw output.
