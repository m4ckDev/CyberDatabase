# Check Codes & Vulnerability Validation

Metasploit modules may implement a check method. A check is not inherently read-only: some actively trigger a vulnerability. Inspect source documentation and obtain authorization before execution.

## Check result meanings

| Result | Interpretation |
|---|---|
| Unknown | Evidence insufficient, possibly due to communication errors |
| Safe | The module did not establish exploitability under tested conditions |
| Detected | Relevant service identified; vulnerability undetermined |
| Appears | Indirect indicators suggest possible exposure |
| Vulnerable | The check reports direct evidence of the vulnerability |
| Unsupported | No check implementation is available |

These codes describe module-specific findings. A Safe result does not prove that every vulnerability in a product is absent. An Appears result is not proof of exploitation.

## Evidence hierarchy

1. Vendor advisory and accurate local build inventory.
2. Service observations and configuration evidence.
3. Module metadata matched to exact prerequisites.
4. Documented authorized non-destructive validation.
5. Independent evidence and patched comparison.

## Patch comparison matrix

| Field | Baseline VM | Updated VM |
|---|---|---|
| OS build | Record | Record |
| Product build | Record | Record |
| Security update IDs | Record | Record |
| App configuration | Record | Match baseline where possible |
| Test scope | Single owned VM | Single owned VM |
| Detection result | Record | Record |
| Evidence artifact | Record | Record |

Establish two clean snapshots. Do not use a previously compromised snapshot as the patched control; persistent artifacts may be mistaken for a patch bypass. Record whether vendor instructions require a reboot, configuration wizard or key rotation.

## Conclusion examples

- Observation: service present.
- Possible: product build falls within vendor affected range.
- Confirmed: documented evidence establishes the precise security issue.
- Unknown: missing patch inventory or ambiguous test result.

If results conflict with a current vendor advisory, preserve sanitized evidence and report privately. Do not publish a new CVE identifier without assignment.

Sources: https://docs.metasploit.com/api/Msf/Exploit/CheckCode.html and https://docs.metasploit.com/docs/development/developing-modules/guides/how-to-write-a-check-method.html
