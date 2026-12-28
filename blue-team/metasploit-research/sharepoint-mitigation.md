# Mitigation and Incident Response — CVE-2025-53770

## Priorities

1. Restrict access to potentially exposed SharePoint systems. Where appropriate isolate affected hosts, preserve evidence and coordinate containment.
2. Consult the Microsoft security update guide for the installed edition and apply current applicable cumulative security updates. Historical update references are not a substitute for the latest guidance; use Microsoft's current security update information for the affected edition.
3. Review anti-malware integration (AMSI) and endpoint protection configuration.
4. Follow the vendor's documented procedure for farm-wide ASP.NET machine-key rotation and IIS restart. Coordinate change windows and verify application health.
5. If compromise is suspected, investigate before declaring a patched system clean.

## Incident response checklist

- **Containment:** restrict access and isolate affected assets as appropriate.
- **Investigation:** preserve IIS and SharePoint ULS logs, EDR telemetry, relevant file metadata and forensic images as authorized. Review unexpected ASPX files, services, scheduled tasks and registry persistence indicators.
- **Eradication:** validate suspected artifacts and coordinate removal or clean rebuild with the incident response team. Do not blindly delete files or disable services based on names alone.
- **Recovery:** verify applicable updates, review compromised credentials and cryptographic keys, restore from trusted backups if required, and confirm farm health.
- **Lessons learned:** document the timeline, test monitoring improvements, and review segmentation.

## Retest and evidence

Record installed builds, patch inventory, machine-key rotation completion (never record secret keys), endpoint protection status, service health and alert outcomes. Keep screenshots and logs in restricted evidence storage.

## Draft review

The original draft's KB5029250–KB5029253 mapping and custom hardening commands are not relied on here. The proposed automatic configuration changes and key-generation code are untested and could disrupt the farm.

Vendor guidance: https://www.microsoft.com/en-us/msrc/blog/2025/07/customer-guidance-for-sharepoint-vulnerability-cve-2025-53770/
