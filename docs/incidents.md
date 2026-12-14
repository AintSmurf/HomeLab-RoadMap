# Incident Records

## Network outage — 2 December 2026

External connectivity was lost. Restarting the firewall appliance and MikroTik switch restored service. A hardware thermal issue was considered, but retained evidence does not establish the root cause. Recovery after simultaneous restarts does not isolate the failing component.

## Switch management interruption — early December 2026

A bridge PVID modification interrupted IP-based MikroTik management. WinBox remained available through an alternative management path. Reverting the PVID change restored IP management access. The incident demonstrated the operational dependency between bridge management membership and ingress VLAN classification; the exact frame-level cause was not captured.

## Intermittent Docker DNS failures — from 6 December 2026

Long-running Docker application workers reported name-resolution exceptions while accessing external APIs. The container resolver used Docker's embedded DNS forwarding, while the Ubuntu host used the OPNsense Unbound resolver. Direct resolver queries returned records during individual checks, and packet captures showed traffic to external service endpoints. Intermittent failures persisted despite successful spot checks.

```mermaid
flowchart LR
    APP[Application worker] --> EMB[Docker embedded DNS]
    EMB --> HOST[Host DNS configuration]
    HOST --> UNBOUND[OPNsense Unbound]
    UNBOUND --> EXT[External DNS resolution]
```

The investigation did not conclusively identify which stage caused the intermittent failures. Root cause remains unresolved in the recorded evidence.

## Inter-VLAN policy discrepancy — 9 December 2026

A workstation initially received ICMP replies from the server segment despite the intended isolation policy. After firewall rule changes and an OPNsense restart, the same requests timed out. The observed path was blocked as intended; whether existing states or another rule interaction explained the initial discrepancy was not established.

See [recorded validation](validation.md) for the sanitized result.
