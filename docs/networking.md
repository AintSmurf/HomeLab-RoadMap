# Network Implementation

## WAN and network services

OPNsense runs on a dedicated Intel N150 appliance connected to the GF25C fiber ONT. WAN connectivity uses PPPoE. OPNsense provides DHCP on the configured internal networks and Unbound DNS resolution. The MikroTik switch is not used as the inter-VLAN routing authority.

## VLAN architecture

```mermaid
flowchart TB
    FW[OPNsense VLAN gateways] -->|Tagged uplink| SW[MikroTik bridge]
    SW --> V10[VLAN 10 / Management]
    SW --> V20[VLAN 20 / Servers]
    SW --> V30[VLAN 30 / IoT]
    SW --> V40[VLAN 40 / Home Assistant]
    SW --> LAN[Untagged trusted LAN]
    V20 --> P5[Pi 5]
    V40 --> P4[Pi 4]
    V30 --> AP[ASUS IoT SSID mapping]
```

The diagram separates logical VLAN membership from physical links. Management VLAN membership does not imply that every administrative interface has already migrated to that VLAN.

## MikroTik switching

The CRS310 bridge uses VLAN filtering with tagged uplinks and untagged access-port membership. Port VLAN IDs classify untagged ingress frames. The server and Home Assistant hosts occupy dedicated VLANs. During implementation, a bridge PVID change interrupted IP-based switch administration; reverting it restored access. MAC-based WinBox provided an alternative management path during recovery.

## Wireless access

The ASUS TUF-AX5400 runs Asuswrt-Merlin with MerVLAN for SSID-to-VLAN mapping. Interface mapping was examined over SSH, and MerVLAN dry-run output was used during configuration. A wireless client subsequently obtained an address belonging to the IoT network, confirming the observed SSID placement. Trusted wireless traffic remains separate from the IoT SSID.

## Policy and addressing

| VLAN | Function | Routing policy |
| --- | --- | --- |
| 10 | Management | Administrative access to infrastructure |
| 20 | Servers | Required application and management flows |
| 30 | IoT | General internet access disabled by policy |
| 40 | Home Assistant | Integration traffic and required external services |
| Untagged | Trusted LAN | Restricted access to protected segments |

IPv6 was disabled in the recorded configuration. IPv6 connectivity checks from the workstation failed. This observation does not constitute a complete IPv6 security audit.

See [validation](validation.md) for recorded outcomes and [security](security.md) for policy boundaries.
