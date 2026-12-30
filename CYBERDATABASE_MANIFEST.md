# CyberDatabase Consolidation Manifest

CyberDatabase is the primary repository for m4ckDev cybersecurity material: research, scripts, labs, tools, defensive and offensive-security references, threat intelligence, automation, training projects, AI/security tooling, hardware references, and the CyberDeck platform.

## Existing CyberDatabase content

The following existing areas remain in place and are treated as first-class CyberDatabase projects:

- `AI/`
- `CyberDeck/`
- `RaspberryCommandCenter/`
- `cheatsheets/`
- `docs/`
- `hardware/`
- `replit-cyberops/`
- `wifi-sentinel/`

## Direct-link resource directory

External training and personal-security links supplied from the CYBERSEC TOOLS board are maintained under `references/resource-directory/`.

- `TRAINING.md` includes every visible training label: CYBERSEC CERT ROADMAP, TryHackMe, Hack The Box, OverTheWire, LetsDefend, WiFiChallenge, PortSwigger Academy, W3Schools, CompTIA, OffSec, PECB, BBRadar and TIDE.
- `PERSONAL_SECURITY.md` includes every visible personal-security label: Privacy.Sexy, Schiffer Soft, Defensive Computing Checklist, Security List, Awesome Privacy, Search Engine Party, Secure Messaging Apps, Should I Remove It, JustDeleteMe, Surveillance Self-Defense, Emailnator, Searx, YourDigitalRights, SMS Verification, SMSTEMP, PrivacyTools, Opt Out Broker, DoNotPay, MailTicking and Temp Mail.
- Confirmed resources use direct links. Where a Start.me bookmark destination could not be independently verified, the original label and source-board URL are retained instead of guessing.

The underground labels shown in the supplied Dark Web panel are tracked under `references/threat-intelligence/DARK_WEB_WATCHLIST.md`. That file includes Exploit.in, DarkNet Army, Verified and BHF using public defensive threat-intelligence/research references rather than operational criminal-forum access links.

## Supplied Start.me collections

Source-level provenance and recovered bookmark inventories are maintained under `references/startme/` for:

- https://start.me/p/bpjxDe/cybersec-tools — CYBERSEC TOOLS
- https://start.me/p/kx5qL5/osint-darkweb-russia — OSINT: Darkweb & Russia
- https://start.me/p/DPYPMz/the-ultimate-osint-collection — The Ultimate OSINT Collection

The Ultimate OSINT Collection has a rendered archive captured on 2022-03-26; CyberDatabase recovered and grouped 245 displayed resource entries from that snapshot in `references/startme/ULTIMATE_OSINT_COLLECTION_2022-03-26.md`.

Start.me's current public application does not expose a complete bookmark payload to the static client used for repository consolidation. Exact current authenticated HTML exports can be converted without URL normalization or deduplication using `scripts/import_startme_export.py`. Unknown destinations are never guessed.

## Hardware directory

`hardware/README.md` is the centralized purchasing and source directory for security-lab hardware represented in the CYBERSEC TOOLS source and related CyberDatabase research.

It includes manufacturer or reseller links for:

- The Hacker's Hardware Toolkit catalog
- Hak5
- KSEC
- Hacker Warehouse
- Biscuit Shop
- OzHack
- Raspberry Pi 4
- M5Stack Cardputer
- ESP32 development boards
- Proxmark3
- WiFi Pineapple
- ALFA AWUS036ACM
- USB Rubber Ducky
- Bash Bunny
- Shark Jack
- Packet Squirrel Mark II
- LAN Turtle
- O.MG Cable
- Flipper Zero
- HackRF One and HackRF bundles
- iCopy-XS
- KeyGrabber / hardware keyloggers
- USBKill electrical stress-testing hardware
- Sparrows, SouthOrd and KSEC physical-security training tools, practice cylinders, disc-detainer tools, bypass tools, air wedges and lock-pick kits

Technical hardware/IoT notes belong under `knowledge-base/hardware-iot/`. The hardware directory should favor manufacturer stores and authorized distributors where possible, while retaining historical links for discontinued lab devices.

## AI consolidation

The synchronization workflow imports the complete public `m4ckDev/Claude-skills` repository into:

- `AI/Claude-Skills/`

This location preserves the original repository structure, skill definitions, plugin metadata, templates, README files, per-skill licenses, and `THIRD_PARTY_NOTICES.md`. The synchronized source should remain intact so attribution and third-party licensing stay associated with the relevant files.

Related AI material includes `AI/multi-llm-router/` and CyberDatabase-authored AI security material under `knowledge-base/ai-security/`.

## Consolidated public repositories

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

Each project retains its own directory, documentation, provenance and applicable licensing. The original repositories can be archived after migration verification.

The Metasploit repository includes its imported main-branch commit history, with one missing file subsequently removed. Other consolidated projects originated as synchronized snapshots.

## HackTricks mirror

`references/hacktricks-upstream/` is an automatically refreshed source mirror of the public `HackTricks-wiki/hacktricks` repository. This is kept separate from original CyberDatabase material so upstream attribution, licensing, and provenance remain clear.

CyberDatabase-specific additions and rewritten material should go under `knowledge-base/` rather than modifying the upstream mirror directly.

## External security research sources

Curated third-party research sources are maintained under `references/security-research/` as source-specific subdirectories rather than copied into CyberDatabase-owned documentation.

Current sources:

- `references/security-research/payloads-site/` — Payloads.site web application payload library reference and mapping to `knowledge-base/web-security/`.
- `references/security-research/vx-underground/` — vx-underground papers, platform research, malware-defense material, YARA resources, threat-analysis archives, and research mapping to `knowledge-base/malware-analysis/`, forensics, detection, incident response, Windows, and Linux topics.

Live malware binaries and large malware-sample archives are not mirrored into CyberDatabase. Research indexes, papers, defensive material, source links, and CyberDatabase-authored analysis workflows are kept instead.

## Private repositories intentionally not copied into this public repository

These cybersecurity-related repositories were detected but are private and therefore are not automatically copied into public CyberDatabase:

- `m4ckDev/Hacker-Scripts`
- `m4ckDev/Osiris`
- `m4ckDev/cybersecurity-school-mackinnontech`

This prevents accidental publication of material that was intentionally stored privately. They can be consolidated later if CyberDatabase is made private or after their contents are reviewed for public release.

## Repository layout

- `AI/` — AI models, tools and infrastructure
- `CyberDeck/` — CyberDeck platform
- `Metasploit/` — Dedicated Metasploit documentation
- `RaspberryCommandCenter/` — Raspberry Pi projects
- `blue-team/` — Defensive security
- `red-team/` — Authorized security research
- `labs/` — Cybersecurity labs and simulations
- `knowledge-base/` — Technical reference material
- `education/` — University coursework
- `certifications/` — Certification preparation
- `training/` — Training resources
- `scripts/` — Scripts and automation
- `projects/` — Development projects
- `references/` — External research and reference material
- `homelab/` — Infrastructure and lab documentation
- `cloud-security/` — Cloud security
- `cheatsheets/` — Quick references
- `hardware/` — Hardware documentation
- `docs/` — Repository documentation

## Synchronization

`.github/workflows/sync-cyber-resources.yml` refreshes the Claude Skills snapshot and HackTricks mirror. Generated synchronization commits are made by GitHub Actions and are prevented from recursively re-running the same import job.

