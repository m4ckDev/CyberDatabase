# Setup & Environment

## Components

- Metasploit Framework: Ruby-based modular security testing framework.
- msfconsole: interactive operator interface.
- PostgreSQL: optional persistent inventory and assessment data.
- Module library: implementations and metadata for supported assessments.
- Target VM: isolated system owned or authorized by the researcher.

## Kali Linux setup

Run in a Kali terminal:

```bash
command -v msfconsole
apt-cache policy metasploit-framework
msfconsole -h
```

If missing, install from Kali's configured trusted repositories:

```bash
sudo apt update
sudo apt install metasploit-framework
```

For a Kali-managed database installation:

```bash
sudo systemctl status postgresql
sudo systemctl start postgresql
sudo msfdb init
```

Only initialize a new database; do not reinitialize an existing database without a backup. Packaging and service management differ on other distributions. Use the installer's documentation. Start the console as a normal user where possible.

```text
version
db_status
help
```

A disconnected database does not necessarily mean the console is broken, but database-dependent features may be unavailable.

## Lab network layout

```text
Management workstation
        |
Hypervisor management network
        |
    Isolated vSwitch
     |          |
  Kali VM    Test VM
```

Keep intentionally vulnerable VMs off bridged production networks and block internet access. Use a distinct virtual network and firewall rules; NAT alone does not guarantee isolation. A snapshot is not a network security control.

## Preflight

Record VM names, operating system releases, snapshot IDs, framework version, target inventory, firewall rules and authorized test window. Verify local interface configuration with `ip -br addr` and routing with `ip route` in Kali. Verify the target's own configuration from its local console rather than probing unknown systems.

Use a dedicated account, preserve backups, and avoid sensitive real data in test systems. Keep the attacking and monitoring environments synchronized to a consistent clock.

## Updates

Update framework packages through the installation method used originally. Do not mix a package-managed installation with an arbitrary Git checkout. Record versions before and after an upgrade because module behavior can change.

References: https://docs.metasploit.com/ and https://www.kali.org/tools/metasploit-framework/
