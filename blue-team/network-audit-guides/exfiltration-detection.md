# Detecting Data Exfiltration and Beaconing

You cannot watch every byte leave your network, but exfiltration and
command-and-control (C2) traffic have shapes. This guide covers the patterns a
small business or home lab can realistically detect with router/firewall logs,
DNS logs, and endpoint tools.

## Pattern 1: Beaconing

Malware "phones home" on a timer. Legitimate software is chatty and irregular;
beacons are metronomes.

**Look for:** the same host contacting the same external address/domain at
near-constant intervals (every 30s, 60s, 5m) for hours, including overnight
when nobody is working.

**Where:** firewall connection logs, Pi-hole/DNS query logs grouped by client
and domain, router traffic stats.

## Pattern 2: DNS abuse

DNS is allowed everywhere, so it gets abused for both queries-as-messages and
data smuggled in subdomain labels.

**Look for:**

- Very long subdomains (50+ characters) or high-entropy labels
- One client issuing an unusual volume of TXT/NULL record queries
- Queries to a domain you have never seen, at high frequency, from one host

**Where:** Pi-hole or AdGuard logs, Windows DNS analytical logs, `dnstop` on a
gateway. A DNS firewall (e.g., Pi-hole with regex blocks, NextDNS) gives you
both logging and a control point.

## Pattern 3: Unusual outbound destinations and volume

**Look for:**

- A workstation uploading far more than it downloads (ratio inversion)
- Connections to rare countries/ASNs for your context, or to raw IPs with no
  preceding DNS lookup (hardcoded C2)
- Traffic on odd ports, or "HTTPS" to port 443 that your firewall's DPI
  identifies as not-TLS
- Large transfers outside working hours

**Where:** router per-client traffic totals, firewall egress rules with
logging, NetFlow/sFlow if your gear supports it.

## Pattern 4: Cloud and email channels

Modern exfiltration often uses legitimate services: personal cloud drives,
webmail attachments, paste sites, code repos.

**Look for:** uploads to personal accounts of file-sharing services from work
machines, sudden large attachments, sync clients installed where they were
never approved.

**Control:** an allowlist mindset — decide which cloud services the business
uses, and treat the rest as findings, not background noise.

## Baseline first, then alert

1. Log DNS queries centrally (Pi-hole/AdGuard) — cheapest high-value telemetry
   a small network can add.
2. Turn on firewall egress logging; review the top external talkers weekly.
3. Know your normal: which hosts talk to what, roughly how much, and when.
   Detection is mostly "that is new" — you need an "old" to compare against.
4. Egress-filter where you can: workstations should not initiate outbound
   connections on arbitrary ports to arbitrary IPs.

## If you find something

1. Identify the process on the endpoint (Task Manager, `lsof -i`, Sysmon).
2. Preserve logs and note first-seen timestamps before you clean anything.
3. Isolate the host from the network (keep it powered on for memory-resident
   evidence if you plan to investigate properly).
4. Assume any credentials used on that host are compromised; rotate them from
   a clean machine, email and banking first.
