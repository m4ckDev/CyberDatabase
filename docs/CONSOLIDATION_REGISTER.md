# Consolidation register

**Policy:** CyberDatabase is the canonical cybersecurity learning, documentation and portfolio hub. Keep independently deployed applications, games, websites and third-party forks separate. The imports below are reviewed content snapshots, not full repository ancestry merges. Original repositories remain intact until their deletion gate is met. The owner intends to permanently remove redundant original non-app repositories only after a verified migration that preserves unique work and history. Existing forks are explicitly retained.

| Source repository | Disposition | Destination / rationale |
| --- | --- | --- |
| CyberDatabase | Flagship | This repository |
| Cod3r | Merge reviewed snapshot | [AI/models/Cod3r](../AI/models/Cod3r/) — 21 source files and license |
| Cybersecurity-Notes | Merge reviewed snapshot | [Education / UAGC](../education/UAGC/README.md) — 26 files and portable vault |
| ParrotOS | Merge reviewed snapshot | [Homelab workstation](../homelab/workstations/ParrotOS/) — 19 files including license |
| NetworkAuditToolkit | Partial migration; deletion pending | [Defensive guide collection](../blue-team/network-audit-guides/) — five guides and license; original executable components are not consolidated |
| NULLWAVE | Separate application | [Defensive telemetry case-study plan](../projects/wireless-device-telemetry.md); no device-control code consolidated |
| GooglePixel | Partial migration; deletion pending | [Device engineering case-study plan](../projects/mobile-device-engineering.md); no wireless research tooling consolidated |
| Metasploit-Ev3rything | Partial migration; deletion pending | [Defensive assessment research](../blue-team/metasploit-research/) — 15 reviewed study and defensive guides, plus navigation; operational tooling and private research material excluded |
| Android_Custom_Offensive_Security | Redundant; deletion candidate | Only a GitHub Sponsors funding file, identical to the flagship's root funding file; one source commit: `4ce26981c969ba259498e4b5fde7a3d6060c4965`. No substantive project content. |
| m4ckDev | Profile | Point to the flagship roadmap and projects |
| CarrySplit, LumaLilt, NudgList | Separate | Standalone apps |
| Existing private repositories | Separate | Apps, games and deployments; original visibility retained, no private names or contents published |
| Linux-School (organization-owned) | Separate | Independent training CLI and website |
| burp-vulners-scanner, developer-roadmap, ESP32Marauder, getsploit, hak3r, LeakLooker-X, maigret, malware-bible, metatron, nmap-vulners, OSINT, osint_stuff_tool_collection, the-book-of-secret-knowledge | Separate | Third-party forks; respect upstream licenses, attribution and maintenance |

## Migration acceptance

- Each reviewed snapshot is recorded with source revision and original license where present.
- Snapshot imports do not transfer historical commit ancestry. Preserve unique source history before deleting originals.
- Do not copy private projects, confidential course/exam material, secrets, raw evidence or military/work information.
- Do not build a consolidated operational offensive toolkit. Use official guided training services for practical exercises.
- Verify file content and links before directing new study into CyberDatabase.
- Retain third-party forks and standalone apps. Delete original redundant non-app repositories only after migration and history preservation verification. Do not delete a partially migrated repository.

## Where new work belongs

Start at [ROADMAP.md](../ROADMAP.md). University notes → education; credential notes → certifications; learning platforms → training; original authorized labs → labs; reviewed defensive scripts → security-automation; cloud → cloud-security; portfolio case studies → projects. Use one source of truth and link rather than duplicating content. Existing historical folders remain intact until individually reviewed.
