# Detecting Process Injection and Telemetry Tampering

Process injection — running code inside another process's memory — and
tampering with security telemetry (ETW, AMSI, logging) are standard attacker
moves after initial access. This guide is the defender's view: what these
techniques look like in logs, and the settings that make them noisy.

## Why attackers inject

- Hide inside a trusted process (`explorer.exe`, a browser, `svchost.exe`)
- Inherit the target process's privileges and network access
- Break the link between a malicious file on disk and the running code

## Telemetry that catches it

### Sysmon (Windows)

Install Sysmon with a maintained config (e.g., SwiftOnSecurity's) and watch:

| Event ID | What it shows | Why it matters |
| --- | --- | --- |
| 8 | CreateRemoteThread | One process starting a thread in another — a core injection step |
| 10 | ProcessAccess | Handles opened with VM write/operation rights — injection preparation |
| 25 | ProcessTampering | Process hollowing-style image changes |
| 7 | ImageLoaded | Unexpected DLLs loading into trusted processes |

Alert on combinations: Event 10 (granted access including
`PROCESS_VM_WRITE`) followed by Event 8 from the same source process is a
high-fidelity signal — legitimate software rarely does both to a process it
did not start.

### Built-in Windows logging

- **Microsoft-Windows-Threat-Intelligence** ETW provider exists precisely to
  expose memory operations that user-mode hooks cannot see. EDR products
  consume it; its presence is also why attackers try to blind ETW.
- **AMSI** feeds script content (PowerShell, VBA, JScript) to your AV. A
  sudden silence from AMSI/PowerShell Script Block Logging (Event ID 4104) on
  an active machine is itself a finding.
- **PowerShell Module Logging + Script Block Logging** via Group Policy —
  without them, you are reviewing an attack with the pages torn out.

## Signs of telemetry tampering

- Gaps in ETW/Sysmon/Defender events from a host that is powered on and active
- Defender or EDR service restarts, policy changes, or exclusion additions you
  did not make (log and alert on **exclusion changes** specifically)
- PowerShell sessions producing no 4104 events where they previously did
- Agents reporting "healthy" but sending no data — monitor the monitors

## Hardening that raises the cost

- **Run a modern EDR** and protect it with tamper protection (Defender's is
  on by default in current Windows; verify, do not assume).
- **Credential Guard + HVCI** on supported hardware — shrinks what injected
  code can reach.
- **Attack Surface Reduction rules**: block process creation from WMI/PsExec,
  block credential stealing from LSASS, block Office apps creating child
  processes. Enable in audit mode first, review, then enforce.
- **Least privilege daily accounts** — injection into a high-privilege process
  matters less when nothing high-privilege is running in the session.
- **Patch the initial access, not just the post-exploitation.** Injection is
  step two; phishing, exposed RDP, and unpatched edge services are step one,
  and the toolkit's auditor checks for those.

## Triage questions for a suspected injection

1. Which source process created a thread or opened a handle in which target?
2. Is the source signed, in a normal path, and expected on this machine?
3. What did the target process do next — network connections, child processes?
4. Is the same pattern present on other hosts? (Check before concluding it is
   a one-off.)
