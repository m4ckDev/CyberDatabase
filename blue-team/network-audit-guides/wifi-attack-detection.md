# Detecting and Defending Against WiFi Deauth and Rogue AP Attacks

How to spot deauthentication floods, jamming, and evil-twin access points on a
network you own — and the controls that blunt them.

## What the attack looks like

- **Deauthentication flood:** an attacker spoofs management frames that tell
  clients to disconnect. Clients drop, reconnect, and drop again. Often a
  precursor to an evil-twin or handshake-capture attack.
- **Evil twin / rogue AP:** an access point advertising your SSID with a
  stronger signal, hoping clients roam to it.
- **RF jamming:** continuous noise or packet floods on your channels. Clients
  see very low throughput or cannot associate at all, with no frames to blame.

## Detection

| Signal | Where to look |
| --- | --- |
| Spike in deauth/disassoc frames | AP/controller logs, WIPS dashboard, Wireshark filter `wlan.fc.type_subtype == 0x0c` |
| Same SSID from an unknown BSSID | Controller rogue-AP list, `airodump-ng` survey compared against your inventory |
| Clients flapping between APs | Controller client history, RADIUS logs |
| High channel utilization with few clients | Spectrum/channel stats on the controller — classic jamming signature |
| Sudden RSSI change for your own SSID | Periodic site surveys vs. baseline |

Practical steps:

1. Keep an **inventory** of your legitimate BSSIDs, channels, and locations.
   A rogue is anything broadcasting your SSID that is not on that list.
2. Turn on **rogue AP detection** in your controller/Unifi/Omada/Aruba
   dashboard and alert on it — most platforms have it off or unmonitored.
3. Baseline your environment monthly: a 5-minute survey scan saved to a file
   makes the "new AP" obvious later.

## Mitigation

- **Enable 802.11w Protected Management Frames (PMF)** — "required" where all
  clients support it, "capable" otherwise. PMF makes spoofed deauth frames
  fail, which kills the classic deauth attack outright.
- **WPA3** where possible; WPA2/WPA3 transition mode at minimum. WPA3 requires PMF.
- **Certificate-based authentication (WPA2/WPA3-Enterprise, EAP-TLS)** — clients
  validate the network, so an evil twin without your certificate authority
  cannot complete authentication.
- **Disable legacy low data rates** and band-steer clients to 5 GHz — raises
  the bar and shrinks the useful range of an attacker on 2.4 GHz.
- **Physical check:** a rogue AP in your building has to be somewhere. If the
  controller triangulates it to your space, go look.
- **Wired fallback for critical systems** — point-of-sale, cameras, and
  building controls should not depend solely on WiFi.

## If you suspect active jamming

1. Confirm scope: is it one room, one channel, or the whole band?
2. Check channel utilization and noise floor in the controller.
3. Move critical SSIDs to a cleaner channel/band as a stopgap.
4. Preserve logs and timestamps — deliberate jamming is illegal in most
   jurisdictions (FCC in the US, MIC in Japan) and your logs are the evidence.
