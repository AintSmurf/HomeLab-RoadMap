# Infrastructure Architecture

## Network migration

The original ISP router provided routing, DHCP and internet access on a shared LAN. The migration introduced a dedicated OPNsense appliance, VLAN-aware switching and separate wireless network placement without requiring immediate relocation of application services.

```mermaid
flowchart LR
    subgraph Before[Original network]
      A[ISP router] --> B[Shared LAN]
      B --> C[Clients / servers / IoT]
    end
    subgraph After[Current network]
      D[Fiber ONT] --> E[OPNsense]
      E --> F[MikroTik]
      F --> G[Segmented wired networks]
      F --> H[ASUS access point]
      H --> I[Trusted and IoT wireless]
    end
```

## Physical components

```mermaid
flowchart TB
    ONT[GF25C fiber ONT] --> FW[Intel N150 firewall]
    FW --> SW[CRS310-8G+2S+IN]
    SW --> AP[TUF-AX5400 access point]
    SW --> P5[Raspberry Pi 5]
    SW --> P4[Raspberry Pi 4]
    SW --> PC[Wired workstation]
    AP -. wireless .-> MOBILE[Mobile clients]
    AP -. wireless .-> IOT[Wi-Fi IoT endpoints]
    P4 -. Zigbee .-> Z[Zigbee devices]
```

The diagram represents equipment relationships rather than an exact cabling inventory. The CRS310 provides eight 2.5 GbE copper interfaces and two SFP+ interfaces; actual negotiated link speeds are not recorded here.

## Responsibility boundaries

| Layer | Owner | Responsibility |
| --- | --- | --- |
| WAN | ONT and OPNsense | Fiber handoff and PPPoE session |
| Layer 3 | OPNsense | VLAN gateways, routed firewall policy, DHCP and DNS |
| Layer 2 | MikroTik | Bridge VLAN membership, tagging and ingress classification |
| Wireless | ASUS | SSID mapping and wireless bridging |
| Application | Pi 5 | Container workloads and database persistence |
| Automation | Pi 4 | Home Assistant and device integrations |

Routed flows depend on the firewall; intra-segment switching is handled by the switch. Loss of the core switch can isolate wired hosts even when WAN access is available. Pi 5 failure affects application and database availability, while Pi 4 failure affects home automation independently. No redundant firewall or switch is deployed.
