# Authorized Lab Playbook

## Exercise 1 — Console literacy

Objective: navigate framework and inspect a module without network execution.

1. Start msfconsole and record version.
2. Use help, search and info.
3. Select the HTTP title module and inspect its options.
4. Leave module context using back.

Evidence: version and module metadata. Success: explain required options and module purpose.

## Exercise 2 — Local HTTP inventory

Objective: collect a known benign service observation.

Use the loopback HTTP fixture described in [Auxiliary Scanners](../02-Modules/Auxiliary-Scanners.md). Start the server, capture console output, confirm the expected title and stop the fixture. Check the server log for the request.

Evidence: console output and server log. Success: match both timestamps and distinguish service identification from vulnerability confirmation.

## Exercise 3 — Workspace organization

Create a separate lab workspace, import an existing sanitized authorized scan XML if available, inspect hosts and services, and export to restricted storage. Do not fabricate findings when no scan data exists.

Evidence: workspace name, import result and export hash.

## Exercise 4 — CVE assessment

Select a publicly documented vulnerability. Read the official CVE record, vendor advisory, affected editions, build ranges, required patch and module metadata. Compare against exact local inventory. Document exposure as possible until evidence supports stronger classification.

## Exercise 5 — Patch verification

Prepare a clean baseline and updated comparison VM, record snapshots and update inventory, confirm vendor-required post-install actions, and compare non-destructive observations. Record unknowns and differences in configuration.

## Exercise 6 — Defensive validation

Generate benign test traffic using the local HTTP exercise. Compare application access logs with endpoint and SIEM telemetry. Create a test detection using labeled fixtures; measure false positives and false negatives.

## Final checklist

- [ ] Scope and ownership documented
- [ ] Isolation verified
- [ ] Clean snapshots recorded
- [ ] Exact versions and patches recorded
- [ ] Evidence preserved and sanitized
- [ ] Findings classified accurately
- [ ] Remediation and retest documented
- [ ] Test processes stopped and VM restored
