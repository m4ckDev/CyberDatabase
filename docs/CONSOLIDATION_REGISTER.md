# Consolidation register

**Policy:** CyberDatabase is the canonical cybersecurity learning, documentation and portfolio hub. Keep independently deployed applications, games, websites and third-party forks separate. The imports below are reviewed content snapshots, not full repository ancestry merges. Original repositories remain intact; no deletion, privatization, archival or force pushes are required.

| Source repository | Disposition | Destination / rationale |
| --- | --- | --- |
| CyberDatabase | Flagship | This repository |
| Cod3r | Merge reviewed snapshot | [AI/models/Cod3r](../AI/models/Cod3r/) — 21 source files and license |
| Cybersecurity-Notes | Merge reviewed snapshot | [Education / UAGC](../education/UAGC/README.md) — 26 files and portable vault |
| ParrotOS | Merge reviewed snapshot | [Homelab workstation](../homelab/workstations/ParrotOS/) — 19 files including license |
| NetworkAuditToolkit | Partial merge | [Defensive guide collection](../blue-team/network-audit-guides/) — five guides and license; executable project kept separate |
| NULLWAVE | Separate application | [Defensive telemetry case-study plan](../projects/wireless-device-telemetry.md); no device-control code consolidated |
| GooglePixel | Separate hardware reference | [Device engineering case-study plan](../projects/mobile-device-engineering.md); no wireless research tooling consolidated |
| Metasploit-Ev3rything | Retain separately | No operational tooling or exploit material consolidated; assessment learning and remediation belong in the portfolio |
| Android_Custom_Offensive_Security | Leave unchanged | No substantive migration needed at baseline |
| m4ckDev | Profile | Point to the flagship roadmap and projects |
| CarrySplit, LumaLilt, NudgList | Separate | Standalone apps |
| Existing private repositories | Separate | Apps, games and deployments; original visibility retained, no private names or contents published |
| burp-vulners-scanner, developer-roadmap, ESP32Marauder, getsploit, hak3r, LeakLooker-X, maigret, malware-bible, metatron, nmap-vulners, OSINT, osint_stuff_tool_collection, the-book-of-secret-knowledge | Separate | Third-party forks; respect upstream licenses, attribution and maintenance |

## Migration acceptance

- Each reviewed snapshot is recorded with source revision and original license where present.
- Keep original repositories as the history record. Snapshot imports do not transfer historical commit ancestry.
- Do not copy private projects, confidential course/exam material, secrets, raw evidence or military/work information.
- Do not build a consolidated operational offensive toolkit. Use official guided training services for practical exercises.
- Verify file content and links before directing new study into CyberDatabase.
- Future archive/deletion decisions require a separate verified migration and explicit approval.

## Where new work belongs

Start at [ROADMAP.md](../ROADMAP.md). University notes → education; credential notes → certifications; learning platforms → training; original authorized labs → labs; reviewed defensive scripts → security-automation; cloud → cloud-security; portfolio case studies → projects. Use one source of truth and link rather than duplicating content. Existing historical folders remain intact until individually reviewed.
