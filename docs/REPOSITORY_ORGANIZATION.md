# Repository organization

CyberDatabase is the central home for the m4ckDev cybersecurity learning portfolio. Consolidate original, reviewed educational and defensive materials where it improves navigation and avoids duplicate maintenance.

## Placement rules

| Content | Home |
| --- | --- |
| Local AI model configurations and programming assistants | `AI/models/` |
| AI security research | `knowledge-base/ai-security/` |
| Course notes and study resources | `education/` |
| Certification study plans and original notes | `certifications/` |
| AWS and other cloud security case studies | `cloud-security/` |
| Sanitized homelab architecture and observations | `homelab/` |
| Reviewed project case studies and reports | `projects/` and `reports/` |
| Third-party references | `references/`; preserve attribution and applicable licenses |
| Standalone apps, games, websites, and deployed services | Separate repositories; include only appropriate portfolio summaries |

## Consolidation rules

- Move original material only after reviewing it for secrets, sensitive identifiers, publication permissions, and licensing.
- Do not copy restricted course materials, exam content, private source code, raw sensitive lab data, or military information into this public repository.
- Do not duplicate external forks or vendor code; preserve upstream attribution and licensing where applicable.
- Prefer a small, focused review branch and preserve source repository history. Do not delete or archive source repositories until their owners approve the migration.
- Keep independently deployed apps and their build/release pipelines in their own repositories. A cybersecurity-related app may have a sanitized case study in CyberDatabase without moving its production code.

## First consolidation

[Cod3r](../AI/models/Cod3r/) belongs under AI models, rather than a standalone application repository. Its source snapshot and license are preserved; see its [source record](../AI/models/Cod3r/SOURCE.md).

## Consolidated learning baseline

See the [consolidation register](CONSOLIDATION_REGISTER.md), [master roadmap](../ROADMAP.md) and [monthly schedule](../roadmap/2027-study-schedule.md). The school vault and reviewed workstation/defensive references are now grouped by purpose. Existing repositories remain the source of historical commit ancestry.
