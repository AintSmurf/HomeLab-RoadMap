# Network and Host Security

## Traffic boundaries

OPNsense is the policy enforcement point for routed traffic between internal segments and the WAN. Separation of IoT, application hosting and Home Assistant reduces the scope of unrestricted lateral communication. The management network is intentionally more privileged than the other zones.

```mermaid
flowchart LR
    MGMT[Management] --> FW{OPNsense policy}
    LAN[Trusted LAN] --> FW
    IOT[IoT] --> FW
    HA[Home Assistant] --> FW
    SRV[Servers] --> FW
    FW -->|Explicitly permitted flows| DEST[Authorized destination]
    FW -->|No matching permission| DENY[Denied traffic]
```

This is a policy model, not an export of the live rule set. Stateful return traffic and same-segment Layer 2 traffic are not represented.

## Implemented controls

| Control | Scope |
| --- | --- |
| VLAN isolation | Separate server, IoT, management and Home Assistant segments |
| Stateful firewall | Routed traffic between segments and external networks |
| IoT egress restriction | General internet access disabled by policy |
| UFW | Host ingress restrictions on the Ubuntu application server |
| SSH key authentication | Remote administration and Ansible access |
| IPv6 configuration | Disabled in the recorded deployment |

The observed workstation-to-server ICMP path was denied after firewall changes and restart. SSH and HTTPS exceptions were discussed for development access; their final connectivity results were not recorded. The full rule matrix, host firewall interaction with Docker-published ports and IoT egress have not been exhaustively validated.

Operational addresses, rule ordering, credentials and device identifiers are excluded from this repository.
