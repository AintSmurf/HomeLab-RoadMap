# Recorded Validation Results

The following records summarize observations made during deployment. They are not an exhaustive automated test suite. Exact endpoints and raw configuration exports are omitted.

| Date | Test or observation | Recorded result |
| --- | --- | --- |
| 16 Nov 2026 | DNS lookup through the OPNsense LAN resolver | Domain resolved |
| Early Dec 2026 | MikroTik IP management after bridge PVID reversion | Access restored |
| 6 Dec 2026 | Wireless connection to IoT SSID | Client obtained an address on the intended network |
| 6 Dec 2026 | External service lookup through Unbound | Resolver returned DNS records during individual checks |
| 6 Dec 2026 onward | Docker application DNS resolution | Intermittent name-resolution exceptions persisted |
| 9 Dec 2026 | Workstation ICMP to server before policy correction | Replies received |
| 9 Dec 2026 | Same ICMP path after policy changes and firewall restart | Requests timed out |
| 9 Dec 2026 | Workstation IPv6 connectivity | Connectivity checks failed |
| Nov–Dec 2026 | Host and container metric visibility | Monitoring components operational |

## Firewall validation excerpt

Sanitized transcription of the recorded Windows ICMP results:

```text
Before policy changes:
Reply from [server]: bytes=32 time<1ms TTL=63

After firewall changes and restart:
Request timed out.
Request timed out.
```

The result establishes a change in observed ICMP reachability for one source and destination. It does not establish the behavior of other protocols, all segment pairs or all firewall exceptions. The cause of the initial policy behavior was not conclusively established.
