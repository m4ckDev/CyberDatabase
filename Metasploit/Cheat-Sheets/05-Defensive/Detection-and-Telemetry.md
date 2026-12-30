# Defensive Analysis & SOC Telemetry

Metasploit activity can be studied through authorized test data. Detection should be based on observable behavior, not merely a tool name.

## Telemetry map

| Source | Useful evidence |
|---|---|
| Windows Security log | Process creation (4688, if enabled), logon activity |
| Sysmon | Process creation (1), network connection (3, if configured), file creation (11) |
| PowerShell Operational | Script block logging (4104, where enabled) |
| IIS / web access logs | Request method, path, response, client and timestamp |
| Linux journal/audit | Service events, process execution if configured |
| Network IDS | Protocol and flow alerts |
| EDR | Process ancestry, file and network relationships |
| Wazuh or SIEM | Correlation, enrichment, alert triage |

Event availability depends on audit policy, installed sensors and collection configuration. Missing events do not prove absence of activity.

## Read-only Windows examples

Run on the owned monitoring host or target, using authorized access:

```powershell
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4688; StartTime=(Get-Date).AddHours(-1)} -MaxEvents 20
Get-WinEvent -ListLog '*Sysmon*'
Get-WinEvent -ListLog '*PowerShell*'
```

Security log access may require elevated privileges. If auditing is disabled, record that limitation rather than interpreting empty output as clean.

## Triage model

Correlate request time, source, destination, account, process tree, file changes and network flows. Identify normal administrative and application activity before labeling a result malicious. Use synthetic fixtures or a benign local inventory exercise to validate telemetry collection.

## Detection quality

- True positive: labeled suspicious event correctly identified.
- False positive: benign event incorrectly alerted.
- True negative: benign event correctly ignored.
- False negative: suspicious event missed.

Precision = TP / (TP + FP). Recall = TP / (TP + FN). Report denominators and test sample size.

## Incident handling

Preserve logs and snapshots; isolate affected systems when appropriate; investigate unexpected changes; patch using vendor guidance; validate recovery. Do not automatically delete artifacts based solely on filenames. Restrict access to collected data and coordinate disclosure.

MITRE ATT&CK reference: https://attack.mitre.org/
