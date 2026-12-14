# Homelab Infrastructure

A self-hosted infrastructure environment integrating segmented networking, Linux application hosting, infrastructure monitoring and home automation. The network was migrated from an ISP-managed router to a dedicated firewall and managed switching architecture while retaining existing application and smart-home workloads.

The deployment separates network routing, switching, wireless access and application hosting into distinct components. OPNsense enforces routed network policy, MikroTik provides VLAN-aware Layer 2 switching, and Raspberry Pi hosts run the application and home automation services.

**Deployment snapshot:** 14 December 2026

## Architecture

```mermaid
flowchart TB
    WAN[ISP fiber] --> ONT[GF25C ONT]
    ONT --> FW[OPNsense / Intel N150]
    FW -->|802.1Q uplink| SW[MikroTik CRS310]
    SW --> AP[ASUS TUF-AX5400]
    AP --> TRUST[Trusted wireless clients]
    AP -->|VLAN 30| IOT[Wi-Fi IoT devices]
    SW -->|VLAN 20| P5[Raspberry Pi 5]
    SW -->|VLAN 40| P4[Raspberry Pi 4]
    SW --> LAN[Wired clients]
    P5 --> APP[Docker applications / PostgreSQL / Plane]
    P4 --> HA[Home Assistant / Zigbee]
    MON[Monitoring environment] -.-> P5
```

Logical deployment view; management paths and physical port assignments are omitted.

## Infrastructure inventory

| Component | Platform | Responsibility |
| --- | --- | --- |
| WAN termination | GF25C ONT | Fiber handoff |
| Firewall | Intel N150 / OPNsense | PPPoE, routing, DHCP, Unbound DNS, firewall |
| Core switch | MikroTik CRS310-8G+2S+IN | Layer 2 forwarding and VLAN filtering |
| Wireless | ASUS TUF-AX5400 / Asuswrt-Merlin / MerVLAN | Trusted and IoT wireless access |
| Application host | Raspberry Pi 5 / Ubuntu Server | Docker, PostgreSQL, application services, Plane |
| Automation controller | Raspberry Pi 4 / Home Assistant | Zigbee and smart-home integrations |
| Observability | Prometheus, Grafana, node_exporter, cAdvisor | Host and container metrics |
| Administration | SSH, Ansible, UFW | Remote administration and host access controls |

## Network segmentation

| Network | VLAN | Role |
| --- | --- | --- |
| Management | 10 | Administrative access |
| Servers | 20 | Application and database hosting |
| IoT | 30 | Wireless smart-home endpoints |
| Home Assistant | 40 | Dedicated automation controller |
| Trusted LAN | Untagged | Existing workstation and client access |

Cross-segment traffic is governed by OPNsense firewall policy. The IoT network is configured without general internet access. Home Assistant and application traffic have separate policy requirements. Selected connectivity paths have been tested; comprehensive policy verification is not yet established.

## Implementation and operational findings

| Area | Recorded outcome |
| --- | --- |
| WAN migration | PPPoE connectivity established through the dedicated firewall |
| VLAN switching | VLAN filtering and access-port classification configured |
| Wireless segmentation | IoT SSID assigned to VLAN 30; client obtained an address on the intended network |
| Firewall isolation | Previously reachable server ICMP path blocked after policy changes and firewall restart |
| Monitoring | Prometheus/Grafana host and container metrics operational |
| Management recovery | MikroTik IP management restored after reverting a bridge PVID change |
| DNS investigation | Intermittent application resolution failures isolated to an unresolved host/container/resolver investigation |

## Technical documentation

| Document | Scope |
| --- | --- |
| [Architecture](docs/architecture.md) | Physical and logical responsibilities, migration and dependencies |
| [Networking](docs/networking.md) | VLAN configuration, switching, wireless mapping and WAN services |
| [Security](docs/security.md) | Trust boundaries, firewall policy and host access controls |
| [Services](docs/services.md) | Application and home automation workloads |
| [Observability](docs/observability.md) | Metrics collection and visualization |
| [Automation](docs/automation.md) | SSH, Ansible and container administration |
| [Validation](docs/validation.md) | Recorded connectivity and service observations |
| [Incident records](docs/incidents.md) | Failure symptoms, investigation, recovery and unresolved findings |
| [Architecture decisions](docs/decisions/README.md) | Routing, documentation and workload placement decisions |
| [Roadmap](ROADMAP.md) | Planned infrastructure expansion |

## Deployment scope

Proxmox, centralized logging, SIEM and NAS storage are not deployed in this snapshot. Existing Raspberry Pi workloads remain in service. Operational configurations and credentials are maintained privately; this repository contains sanitized architecture and recorded engineering outcomes.
