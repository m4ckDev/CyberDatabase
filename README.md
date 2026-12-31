<div align="center">

# 🛡️ CyberDatabase

### m4ckDev Cybersecurity Knowledge Base, Labs, Tools & Research

![Cybersecurity](https://img.shields.io/badge/Cybersecurity-Knowledge_Base-blue?style=for-the-badge&logo=hackthebox)
![Linux](https://img.shields.io/badge/Linux-Reference-black?style=for-the-badge&logo=linux)
![Status](https://img.shields.io/badge/Status-Active-success?style=for-the-badge)

**Authorized Security Research and Defensive Use**

</div>

---

CyberDatabase is the central m4ckDev repository for cybersecurity work. It combines original projects, scripts, labs, defensive and offensive-security references, threat intelligence, automation, AI/security tooling, training material, CyberDeck development, hardware references, a maintained HackTricks source mirror, curated external security-research sources, and direct-link resource directories for training and personal security.

## CyberDB CLI — Enterprise Security Operations

A self-hosted, cross-platform defensive security and threat intelligence toolkit.

![Version](https://img.shields.io/badge/version-0.4.0-blue)
![License](https://img.shields.io/badge/License-Apache_2.0-blue)
![CLI Tests](https://github.com/m4ckDev/CyberDatabase/actions/workflows/cyberdb-cli.yml/badge.svg)
![Docker Tests](https://github.com/m4ckDev/CyberDatabase/actions/workflows/cyberdb-docker.yml/badge.svg)
![Supply Chain](https://github.com/m4ckDev/CyberDatabase/actions/workflows/cyberdb-sbom.yml/badge.svg)

### Quick Start

```bash
git clone https://github.com/m4ckDev/CyberDatabase.git
cd CyberDatabase
python -m pip install -e ./cli
cyberdb dashboard
```

### Docker

```bash
docker compose -f cli/compose.yaml build
docker compose -f cli/compose.yaml run --rm cyberdb dashboard
```

### Available Capabilities

| Command | Function |
|---|---|
| dashboard | Interactive security operations console |
| version | Version information |
| doctor | System diagnostics |
| tools | Security resource catalog |
| labs | Training lab discovery |
| learn | Learning resources |
| search | Knowledge base search |
| hash | File integrity verification |
| baseline | Directory integrity monitoring |
| audit | Cross-platform security auditing |
| logs | Windows and Wazuh log analysis |
| intel | Threat intelligence and IOC assessment |

### What's New in v0.4.0

- Apache 2.0 licensing for the original CLI
- Security and contribution policies
- Hardened Alpine container
- Software Bill of Materials generation
- Automated vulnerability assessment and security gate
- Persistent SQLite intelligence database
- Approved MalwareBazaar hash metadata ingestion
- Secure Windows credential storage
- Scheduled threat intelligence updates
- Local file intelligence assessment
- Wazuh IOC correlation
- Threat intelligence dashboard and JSON reporting

**[CLI Documentation](cli/README.md)** |
**[Enterprise Deployment](docs/ENTERPRISE_DEPLOYMENT.md)** |
**[Changelog](cli/CHANGELOG.md)** |
**[Security Policy](SECURITY.md)**

---

## Start here: Cybersecurity learning portfolio

**[Master Cybersecurity Roadmap (2027–2030)](ROADMAP.md)** — the single baseline for degree coursework, A+/Network+/Security+, TryHackMe, AWS, OffSec and portfolio development.

| Workstream | Open |
| --- | --- |
| Monthly and weekly schedule | [2027 execution schedule](roadmap/2027-study-schedule.md) |
| University coursework | [UAGC degree tracker and study vault](education/UAGC/README.md) |
| Certification preparation | [Certification tracker](certifications/README.md) |
| TryHackMe, PortSwigger, HTB, TCM and OffSec | [Training paths and resources](training/README.md) |
| Evidence and case studies | [Flagship portfolio projects](projects/README.md) |
| Infrastructure and cloud | [Homelab](homelab/README.md) · [AWS](cloud-security/AWS/README.md) |
| Defensive learning | [Blue team](blue-team/README.md) · [Security automation](security-automation/README.md) |
| Weekly review | [Study review template](templates/weekly-study-review.md) |
| Repository decisions | [Consolidation register](docs/CONSOLIDATION_REGISTER.md) |

All targets are planned unless verified. The portfolio uses original, sanitized evidence and approved learning environments. Apps and independent deployments remain in separate repositories.

## Repository Map

| Area | Purpose |
|---|---|
| [`AI/`](AI/) | AI, LLM and agent-skill resources, including [Cod3r](AI/models/Cod3r/) and the Claude Skills collection |
| `CyberDeck/` | CyberDeck platform, API, UI, deployment and operations |
| `RaspberryCommandCenter/` | Raspberry Pi command-center and security tooling |
| `hardware/` | Cybersecurity hardware purchasing/reference directory covering vendors and specific lab/security devices |
| `wifi-sentinel/` | Wireless/network monitoring project |
| `replit-cyberops/` | Cyber operations development material |
| `cheatsheets/` | Fast command, protocol and tool references |
| [`pentesting/`](pentesting/) | Authorized security assessment references, lab safety, evidence and reporting |
| `docs/` | CyberDatabase documentation |
| `knowledge-base/` | Original and expanded CyberDatabase cybersecurity field manual |
| `Metasploit/` | Dedicated Metasploit knowledge base and lab documentation |
| `references/hacktricks-upstream/` | Full upstream HackTricks source mirror with provenance kept intact |
| `references/security-research/` | Curated external research sources, including Payloads.site and vx-underground |
| `references/resource-directory/` | Direct-link training, personal-security, and OSINT resource indexes |
| `references/startme/` | Provenance-preserving indexes/mirrors of supplied Start.me cybersecurity and OSINT collections |
| `references/threat-intelligence/` | Defensive threat-intelligence watchlists and public reporting references |
| `scripts/build_hacktricks_index.py` | Builds complete CyberDatabase navigation from the upstream HackTricks table of contents |
| `CYBERDATABASE_MANIFEST.md` | Consolidation scope, source list and repository policy |

## Resource Directory

The CYBERSEC TOOLS links supplied for training and personal security are organized under `references/resource-directory/`.

- `TRAINING.md` includes the certification roadmap, TryHackMe, Hack The Box, OverTheWire, LetsDefend, WiFiChallenge, PortSwigger Academy, W3Schools, CompTIA, OffSec, PECB, BBRadar and the TIDE source-board entry.
- `PERSONAL_SECURITY.md` includes Privacy.Sexy, Defensive Computing Checklist, Security List, Awesome Privacy, Search Engine Party, Secure Messaging Apps, Should I Remove It, JustDeleteMe, EFF Surveillance Self-Defense, Emailnator, Searx, YourDigitalRights, PrivacyTools, DoNotPay, MailTicking and every other label visible in the supplied Personal Security panel.
- Verified external destinations are stored as direct links. Where the original Start.me destination could not be independently verified, the label is retained with the source-board link rather than inventing a destination.

The supplied underground-forum labels are tracked defensively in `references/threat-intelligence/DARK_WEB_WATCHLIST.md` using public threat-intelligence/research references rather than operational criminal-forum access links.

### Start.me source collections

The supplied Start.me collections are tracked under `references/startme/` so provenance is not lost when individual links are reorganized into topical CyberDatabase directories.

- **CYBERSEC TOOLS:** https://start.me/p/bpjxDe/cybersec-tools — source-level coverage map plus the existing training, privacy, hardware, and CTI directories.
- **OSINT: Darkweb & Russia:** https://start.me/p/kx5qL5/osint-darkweb-russia — canonical source record linked to CyberDatabase OSINT/CTI material.
- **The Ultimate OSINT Collection:** https://start.me/p/DPYPMz/the-ultimate-osint-collection — 245 resource entries recovered from the rendered 2022-03-26 archive and preserved by section.

Start.me's current public application is JavaScript-driven, so CyberDatabase also includes `scripts/import_startme_export.py` for lossless ingestion of Start.me's official bookmark HTML export when an authenticated current export is available.

## Hardware Directory

`hardware/README.md` is the CyberDatabase purchasing/reference index for security-lab hardware. It includes direct manufacturer or reseller links for every hardware item captured from the CYBERSEC TOOLS source list, including:

- The Hacker's Hardware Toolkit, Hak5, KSEC, Hacker Warehouse, Biscuit Shop and OzHack
- Raspberry Pi 4, M5Stack Cardputer and ESP32 development hardware
- Proxmark3, iCopy-XS, Flipper Zero and RFID/NFC research hardware
- WiFi Pineapple and ALFA AWUS036ACM wireless hardware
- USB Rubber Ducky, Bash Bunny, Shark Jack, Packet Squirrel Mark II and LAN Turtle
- O.MG Cable and related Hak5 hardware
- HackRF One / HackRF bundles and SDR purchasing references
- KeyGrabber and hardware-keylogger purchasing references
- USBKill electrical stress-testing equipment
- Sparrows, SouthOrd and KSEC physical-security training equipment, practice locks, disc-detainer tools, bypass tools, air wedges and lock-pick kits

The associated technical material lives under `knowledge-base/hardware-iot/`.

## AI Hub

`AI/` is the dedicated home for artificial-intelligence and LLM-related CyberDatabase material.

- [`AI/models/Cod3r/`](AI/models/Cod3r/) is the local Ollama coding mentor and its Python/C++ knowledge base.
- [Repository organization](docs/REPOSITORY_ORGANIZATION.md) defines which materials belong in this hub and which remain standalone.

- `AI/Claude-Skills/` contains a complete synchronized snapshot of `m4ckDev/Claude-skills`.
- The synchronization preserves the original skill definitions, plugin metadata, templates, README files, per-skill licenses, and `THIRD_PARTY_NOTICES.md`.
- `AI/multi-llm-router/` remains available as related multi-provider LLM infrastructure.
- CyberDatabase-authored AI/LLM security research belongs under `knowledge-base/ai-security/` or in an appropriate original project under `AI/`.

## Knowledge Base Coverage

The CyberDatabase field manual is organized to cover the full security lifecycle and the major domains represented in HackTricks, external research sources, and the existing m4ckDev repositories:

- Pentesting methodology, scoping, evidence and reporting
- Networking, discovery, enumeration, routing, tunneling and packet analysis
- Services and protocols including DNS, SSH, FTP, SMTP, SMB, LDAP, Kerberos, SNMP, databases and RDP
- Web application and API security
- Linux, Windows and Active Directory security
- AWS, Azure, GCP, containers and Kubernetes
- Mobile, hardware, IoT and wireless security
- Reverse engineering and binary exploitation concepts
- Forensics and malware analysis
- OSINT and cyber threat intelligence
- Blue-team operations, detection engineering and incident response
- Red-team and authorized adversary-emulation references
- Cryptography and PKI
- AI/LLM security and automation
- Remediation, retesting and security reporting

## External Research Sources

CyberDatabase maintains dedicated subdirectories for external resources so links, provenance, and research notes remain separate from original CyberDatabase content.

- `references/security-research/payloads-site/` — links to https://payloads.site/ and maps its SQLi, XSS, LFI/RFI, command-injection, SSRF, and encoding-oriented web-testing material into the CyberDatabase web-security workflow.
- `references/security-research/vx-underground/` — links to https://vx-underground.org/ and organizes its malware papers, Windows/Linux research, YARA material, malware-defense research, threat-analysis archives, and VXUG publications for CyberDatabase use.
- `knowledge-base/malware-analysis/` — CyberDatabase-owned workflow for static triage, isolated dynamic analysis, detection outputs, and research notes informed by sources such as vx-underground.

External malware binaries are not mirrored into CyberDatabase; research indexes, papers, defensive material, and analysis workflows are kept separate from live samples.

## Consolidated Public Projects

Related repositories are permanently organized by category.

| Original Repository | Current Location |
|---|---|
| 01-cyber-range-blue-team | [`labs/blue-team/01-cyber-range-blue-team/`](labs/blue-team/01-cyber-range-blue-team/) |
| 02-soc-analyst-simulator | [`labs/soc/02-soc-analyst-simulator/`](labs/soc/02-soc-analyst-simulator/) |
| Offensive-Security | [`red-team/Offensive-Security/`](red-team/Offensive-Security/) |
| PowerShell-OpsKit | [`scripts/powershell/PowerShell-OpsKit/`](scripts/powershell/PowerShell-OpsKit/) |
| Pycharm-projects | [`projects/python/Pycharm-projects/`](projects/python/Pycharm-projects/) |
| cyber-games-powershell | [`training/games/cyber-games-powershell/`](training/games/cyber-games-powershell/) |
| deepdarkCTI | [`references/threat-intelligence/deepdarkCTI/`](references/threat-intelligence/deepdarkCTI/) |
| multi-llm-router | [`AI/multi-llm-router/`](AI/multi-llm-router/) |
| waasa-hacker-tool | [`projects/waasa-hacker-tool/`](projects/waasa-hacker-tool/) |
| Metasploit-Ev3rything | [`Metasploit/`](Metasploit/) |

Original documentation, notices and licenses remain with their respective projects. These consolidated projects are no longer automatically synchronized from their original repositories.

Claude Skills and HackTricks retain separate synchronization workflows.

## HackTricks Reference Mirror

CyberDatabase maintains a source mirror of `HackTricks-wiki/hacktricks` under `references/hacktricks-upstream/`. The mirror is intentionally isolated from CyberDatabase-authored material so attribution, provenance and upstream licensing remain clear.

New CyberDatabase explanations, labs, defensive context, checklists and expanded material belong under `knowledge-base/`.

### HackTricks-Derived Field Guides

CyberDatabase extracts and reorganizes the synchronized source into practical guides instead of relying only on the raw mirror:

- `knowledge-base/hacktricks-derived/` — source map and automatically generated complete upstream navigation
- `knowledge-base/methodology/` — assessment workflow
- `knowledge-base/networking/` — host discovery and scanning
- `knowledge-base/services-and-protocols/` — protocol/service triage
- `knowledge-base/web-security/` — application and API testing workflow
- `knowledge-base/linux/` — Linux hardening and privilege-boundary review
- `knowledge-base/windows/` — Windows hardening and telemetry
- `knowledge-base/forensics/` — host, memory, network, container, and file evidence
- `knowledge-base/malware-analysis/` — malware triage, behavior analysis, and defensive outputs
- `knowledge-base/hardware-iot/` — embedded, RFID/NFC, SDR, USB and IoT security
- `knowledge-base/ai-security/` — LLM, agent, MCP, prompt-injection, model, and AI-system security

The synchronization workflow regenerates `knowledge-base/hacktricks-derived/UPSTREAM_INDEX.md` from the current HackTricks `src/SUMMARY.md`, providing a complete navigable map as upstream content changes.

## Private Repositories

Cybersecurity-related private repositories are not copied automatically into this public repository. This prevents accidental publication of private code or training material. See `CYBERDATABASE_MANIFEST.md` for the detected private repositories and consolidation status.

## Common Ports

| Port | Service | Purpose |
|---:|---|---|
| 21 | FTP | File transfer |
| 22 | SSH | Secure remote administration |
| 23 | Telnet | Unencrypted remote terminal |
| 25 | SMTP | Email transfer |
| 53 | DNS | Name resolution |
| 80 | HTTP | Web traffic |
| 123 | NTP | Time synchronization |
| 389 | LDAP | Directory services |
| 443 | HTTPS | Encrypted web traffic |
| 445 | SMB | Windows file and printer sharing |
| 636 | LDAPS | LDAP over TLS |
| 1433 | MSSQL | Microsoft SQL Server |
| 3306 | MySQL | MySQL database |
| 3389 | RDP | Windows Remote Desktop |
| 5432 | PostgreSQL | PostgreSQL database |
| 8080 | HTTP Alt | Common alternate web service |

## Database Entry Standard

New technical notes should include, when applicable:

```text
Topic
Purpose
Environment / Scope
Commands / Procedure
Expected Result
Evidence / Observations
Security Significance
Detection
Mitigation / Hardening
References / Attribution
```

## Support the work

If CyberDatabase or the other m4ckDev projects are useful to you, you can support continued development through **GitHub Sponsors**:

**[Sponsor m4ckDev](https://github.com/sponsors/m4ckDev)**

Sponsorship helps support open-source security research, lab hardware, test devices, infrastructure, hosting, and technical documentation. See [SPONSORING.md](SPONSORING.md) for details.

## Responsible Use

CyberDatabase is intended for cybersecurity education, administration, defense, research, lab work, and authorized security testing. Only assess systems, networks, accounts, applications, hardware and physical systems you own or have explicit permission to test.

Third-party material remains subject to its original license and attribution requirements. Do not remove upstream copyright, attribution or license notices from synchronized content.

---

<div align="center">

**Built and maintained by [m4ckDev](https://github.com/m4ckDev)**

</div>
