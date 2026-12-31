# Nmap Cheat Sheet

> CyberDatabase | Network Security | Command Reference

Nmap (Network Mapper) is an open-source utility for network inventory, connectivity testing, service identification and security auditing.

**Scope:** Run these examples only on your own systems or within a documented, authorized assessment. Examples use an isolated lab host (192.168.56.10) and your local machine (127.0.0.1). Replace these values with an approved lab target.

## Table of Contents

1. [Basics](#1-basics)
2. [Scan profiles](#2-scan-profiles)
3. [Host discovery](#3-host-discovery)
4. [Port selection](#4-port-selection)
5. [Service and operating system identification](#5-service-and-operating-system-identification)
6. [DNS, IPv6 and diagnostics](#6-dns-ipv6-and-diagnostics)
7. [Timing and reliability](#7-timing-and-reliability)
8. [Nmap Scripting Engine](#8-nmap-scripting-engine)
9. [Output and reporting](#9-output-and-reporting)
10. [Interpreting results](#10-interpreting-results)
11. [Common ports](#11-common-ports)
12. [Defensive lab checklist](#12-defensive-lab-checklist)
13. [References](#13-references)

## 1. Basics

### Command syntax

```bash
nmap [options] [authorized-target]
```

| Command | Purpose |
| --- | --- |
| `nmap --version` | Show installed version. |
| `nmap -h` | Show the installed version's help text. |
| `nmap 127.0.0.1` | Inspect common TCP ports on your computer. |
| `nmap 192.168.56.10` | Standard scan of an authorized lab host. |

On Linux, some scan types require root privileges; on Windows, certain raw-packet operations require administrative access and Npcap.

## 2. Scan profiles

| Profile | Lab example | Purpose |
| --- | --- | --- |
| Regular | `nmap 192.168.56.10` | Standard common-port scan. |
| Quick | `nmap -F 192.168.56.10` | Scan a smaller set of common ports. |
| TCP connect | `nmap -sT 192.168.56.10` | Use the operating system's TCP connect mechanism. |
| TCP SYN | `sudo nmap -sS 192.168.56.10` | Determine TCP port states using SYN probes. |
| Limited UDP | `sudo nmap -sU -p 53,123 192.168.56.10` | Check selected UDP services. |
| Service inventory | `nmap -sV 192.168.56.10` | Identify responding services and versions. |
| OS detection | `sudo nmap -O 192.168.56.10` | Attempt to fingerprint the operating system. |
| Detailed / intense | `sudo nmap -A 192.168.56.10` | Enable OS detection, version detection, default scripts and traceroute. |
| Discovery only | `nmap -sn 192.168.56.10` | Check host availability without a port scan. |

The detailed profile is more intrusive than a regular scan. Use it only on an isolated test machine with an approved testing window. It is not a full-port scan or a complete vulnerability assessment.

## 3. Host discovery

| Option | Purpose |
| --- | --- |
| `-sn` | Host discovery without port scanning. |
| `-sL` | List targets without sending port-scan probes; DNS queries may occur. |
| `--reason` | Display the reason Nmap assigned a reported state. |

```bash
# Check one lab machine
nmap -sn 192.168.56.10

# Check the scope of a single target without reverse DNS
nmap -sL -n 192.168.56.10
```

Discovery results are not proof of absence: a host may be online while blocking probes.

## 4. Port selection

| Option | Purpose |
| --- | --- |
| `-p 443` | Select one port. |
| `-p 22,80,443` | Select a comma-separated list. |
| `-p 1-1024` | Select a contiguous port range. |
| `-p-` | Select TCP or UDP ports 1 through 65535 for the chosen scan type. |
| `-F` | Fast scan using fewer common ports. |
| `--top-ports 20` | Select 20 commonly observed ports. |
| `--exclude-ports 25,110` | Omit specified ports from the selected scan. |
| `--open` | Display ports Nmap considers open or potentially open. |

```bash
# Check a known HTTPS service
nmap -p 443 192.168.56.10

# Check selected ports on a lab server
nmap -p 22,80,443 192.168.56.10

# Check every TCP port on your own computer
nmap -p- 127.0.0.1
```

## 5. Service and operating system identification

| Option | Purpose |
| --- | --- |
| `-sV` | Probe services to identify software and versions. |
| `--version-light` | Use lightweight version probing. |
| `--version-intensity` | Set version-probe intensity (0–9); higher values increase probing. |
| `-O` | Attempt operating system detection. |
| `--osscan-limit` | Attempt OS detection when conditions are more promising. |
| `-A` | Enable OS/version detection, default scripts and traceroute. |

```bash
# Identify a service on a designated lab port
nmap -sV -p 443 192.168.56.10

# Lightweight identification of a local service
nmap -sV --version-light -p 8080 127.0.0.1

# OS inventory of one approved lab host
sudo nmap -O 192.168.56.10
```

Treat software and OS results as estimates until verified against the machine's actual inventory.

## 6. DNS, IPv6 and diagnostics

| Option | Purpose |
| --- | --- |
| `-n` | Disable reverse DNS resolution. |
| `-R` | Always attempt reverse DNS resolution. |
| `-6` | Enable IPv6 scanning. |
| `--traceroute` | Attempt to determine the network path. |
| `--iflist` | Display local interfaces and routes. |
| `-v` | Increase verbosity. |
| `-vv` | Increase verbosity further. |
| `-d` | Enable debugging output. |
| `--reason` | Explain reported port or host states. |

```bash
# Local interface and routing inventory
nmap --iflist

# IPv6 loopback check
nmap -6 ::1

# Check explicitly selected ports and show state reasons
nmap -n --reason -p 80,443 192.168.56.10
```

## 7. Timing and reliability

| Option | Purpose |
| --- | --- |
| `-T2` | Conservative timing profile. |
| `-T3` | Normal timing profile (default). |
| `-T4` | Faster timing suitable for reliable, isolated lab networks. |
| `--host-timeout 2m` | Limit time spent on one host. Results may be incomplete. |
| `--max-retries 2` | Limit port-scan probe retransmissions. |
| `--stats-every 10s` | Print periodic progress statistics. |

```bash
# Normal timing for a single approved lab host
nmap -T3 -p 80,443 192.168.56.10

# Display progress while scanning your own workstation
nmap --stats-every 10s 127.0.0.1
```

Higher speeds can increase network load and reduce accuracy on unreliable links. Avoid aggressive timing on production or fragile equipment.

## 8. Nmap Scripting Engine

The Nmap Scripting Engine (NSE) extends Nmap using Lua scripts. Scripts have different purposes and levels of intrusiveness. Review the script documentation and source before running anything against a system.

### Defensive examples

```bash
# View documentation for a specific script without executing it
nmap --script-help ssl-cert

# Examine the certificate of a designated lab HTTPS server
nmap -p 443 --script ssl-cert 192.168.56.10

# Read the title of a local development web application
nmap -p 8080 --script http-title 127.0.0.1
```

| Option | Purpose |
| --- | --- |
| `--script-help NAME` | Display information about a named script. |
| `--script NAME` | Execute the explicitly selected NSE script. |

Do not assume that script categories such as default or safe guarantee zero operational impact. Review scope, script behavior and system sensitivity first.

## 9. Output and reporting

| Option | Purpose |
| --- | --- |
| `-oN report.txt` | Save a human-readable normal report. |
| `-oX report.xml` | Save structured XML output. |
| `-oG report.gnmap` | Save legacy grepable output. |
| `-oA report` | Save normal, XML and grepable output with the specified base name. |
| `--append-output` | Append relevant file output instead of replacing it; XML may require repair. |
| `--noninteractive` | Disable keyboard-based runtime interaction. |

```bash
# Save a service check for an approved lab host
nmap -p 80,443 -oN lab-report.txt 192.168.56.10

# Save a local audit in all standard file formats
nmap -oA localhost-baseline 127.0.0.1
```

- Normal: good for human review.
- XML: preferred for structured processing and report generation.
- Grepable: legacy format; prefer XML for new tooling.

Before publishing reports, remove private addresses, hostnames, device identifiers, software inventories and sensitive operational details.

## 10. Interpreting results

| State | Meaning |
| --- | --- |
| `open` | A service is accepting connections or responding to probes. |
| `closed` | The port is reachable but has no listening service. |
| `filtered` | A network filter prevents reliable determination. |
| `unfiltered` | The port responds, but its open/closed status is unresolved. |
| `open&#124;filtered` | Nmap cannot distinguish an open port from a filtered port. |
| `closed&#124;filtered` | Nmap cannot distinguish a closed port from a filtered port. |

Example (illustrative):

```text
PORT     STATE     SERVICE
22/tcp   open      ssh
80/tcp   closed    http
443/tcp  filtered  https
```

An open port is not automatically a vulnerability. A filtered port is not proof of security. Compare scan results with expected services, firewall policy and the system's actual configuration.

## 11. Common ports

| Port | Protocol | Common use |
| --- | --- | --- |
| 20–21 | TCP | FTP |
| 22 | TCP | SSH |
| 23 | TCP | Telnet |
| 25 | TCP | SMTP |
| 53 | TCP/UDP | DNS |
| 67–68 | UDP | DHCP |
| 80 | TCP | HTTP |
| 110 | TCP | POP3 |
| 123 | UDP | NTP |
| 143 | TCP | IMAP |
| 161–162 | UDP | SNMP |
| 389 | TCP/UDP | LDAP |
| 443 | TCP | HTTPS (HTTP/3 commonly uses UDP) |
| 445 | TCP | SMB |
| 465 / 587 | TCP | SMTP submission |
| 636 | TCP | LDAPS |
| 993 | TCP | IMAPS |
| 995 | TCP | POP3S |
| 1433 | TCP | Microsoft SQL Server |
| 3306 | TCP | MySQL |
| 3389 | TCP/UDP | RDP |
| 5432 | TCP | PostgreSQL |
| 5900 | TCP | VNC |
| 6379 | TCP | Redis |
| 8080 | TCP | Alternate HTTP / application service |

Ports are conventions, not guaranteed service identities.

## 12. Defensive lab checklist

- [ ] Confirm authorization, approved IP addresses and testing window.
- [ ] Record scanner version and network location.
- [ ] Start with a limited connectivity check.
- [ ] Validate selected ports against expected services.
- [ ] Compare scan findings to the host's local configuration.
- [ ] Check firewall and service logs for the expected traffic.
- [ ] Investigate unexpected exposed services.
- [ ] Save a baseline report.
- [ ] Remediate configuration issues and verify changes.
- [ ] Sanitize findings before committing to GitHub.

### Local validation

On Linux:

```bash
ss -tuln
```

On Windows PowerShell:

```powershell
Get-NetTCPConnection -State Listen
Get-NetUDPEndpoint
```

Use these local commands to confirm listening ports independently of network scanning.

## 13. References

- [Nmap official reference guide](https://nmap.org/book/man.html)
- [Nmap official service and version detection documentation](https://nmap.org/book/man-version-detection.html)
- [Nmap official port selection documentation](https://nmap.org/book/man-port-specification.html)
- [Nmap project](https://nmap.org/)

This cheat sheet focuses on routine inventory, authorized lab testing and defensive auditing. It is not an exhaustive catalog of every scan mechanism or NSE script; evasion, impersonation, credential attacks and exploitation procedures are not included.
