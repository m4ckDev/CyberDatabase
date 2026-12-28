# PowerShell: local network inventory

| Command | Use |
| --- | --- |
| `Get-NetIPConfiguration` | Review local interface, route-to-gateway and DNS configuration |
| `Get-NetTCPConnection -State Listen` | List locally listening TCP sockets |
| `Get-Process -Id <PID>` | Look up the process behind a listener; replace `<PID>` with the numeric owning process ID |

A loopback address is local to the machine. A wildcard binding listens on applicable interfaces; whether another device can connect still depends on firewall and network controls.
