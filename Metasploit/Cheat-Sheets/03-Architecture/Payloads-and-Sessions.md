# Payloads & Sessions — Architecture Reference

## Concepts

An exploit triggers a flaw; a payload defines an action that follows successful execution. A handler is the framework component responsible for relevant session communication. A session is an established interaction context, not a guarantee of administrator-level access.

| Term | Explanation |
|---|---|
| Single / stageless | Payload delivered as one logical unit |
| Stager | Initial component that establishes conditions for a later stage |
| Stage | Subsequent payload component |
| Reverse connection | Remote process initiates a connection back |
| Bind connection | Remote process exposes a listening endpoint |
| Architecture | Instruction set or runtime, such as x64 |
| Meterpreter | Extensible Metasploit session type |
| Command shell | Session using an operating system shell |
| Handler | Component managing the applicable communication |

Payload names can encode platform, architecture and transport. Compatibility also depends on module-specific constraints and runtime support. A payload type or session name alone cannot establish privilege level.

## Inspect metadata

```text
show payloads
sessions -h
sessions -l
jobs
```

Run context-sensitive commands only where supported. The session list can show identifiers and type information; it is not a forensic record of every action.

## Defensive interpretation

- Unexpected child processes of a web server are worth investigating.
- New network listeners and unexpected outbound connections can be suspicious.
- Process ancestry, identity, destination and timestamps provide context.
- TLS traffic may hide content from passive network monitors.
- A session ending does not prove the target is clean.

## Lifecycle control

Maintain a record of authorized test activity. End owned test sessions after evidence preservation, verify that test processes and listeners are no longer present, then restore the clean VM snapshot. Do not disable monitoring or clear event logs to conceal activity.

This guide intentionally covers architecture and observation rather than payload generation, delivery, persistence or evasion.

Source: https://docs.metasploit.com/docs/using-metasploit/basics/how-payloads-work.html
