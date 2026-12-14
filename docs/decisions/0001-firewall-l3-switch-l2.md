# ADR-0001 — Centralize L3 on OPNsense

**Status:** Adopted  
**Context:** A segmented environment requires predictable inter-VLAN routing and policy, while the MikroTik CRS310 is well-suited to efficient VLAN-aware switching.

## Decision

Use **OPNsense** for gateways, inter-VLAN routing, DHCP/DNS and firewall decisions. Use the **MikroTik CRS310** as a Layer 2 switch carrying tagged/untagged VLANs. Keep **ASUS** in access-point mode for wireless clients and SSID-to-VLAN mapping.

## Benefits

- One policy enforcement and troubleshooting location for cross-segment traffic.
- More consistent security logging and rule review.
- Clear separation of responsibilities between WAN edge, switch fabric and Wi-Fi.

## Tradeoffs

- The firewall is a central dependency for routed connectivity.
- Trunk / bridge VLAN mistakes can remove access to management endpoints.
- Network changes must be coordinated across router, switch and AP.

**Review trigger:** a requirement for high availability, a second firewall, substantial bandwidth growth, or a new routing design.
