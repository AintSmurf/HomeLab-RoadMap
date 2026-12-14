# ADR-0003 — Retain Existing Workload Placement

**Status:** Adopted

## Decision

Retain application and database workloads on Raspberry Pi 5 and Home Assistant on Raspberry Pi 4 while the separate Proxmox host remains undeployed.

## Rationale

The application host runs persistent and long-running services. Moving them before the virtualization platform is available would introduce unnecessary disruption. Separate hypervisor deployment allows resource allocation, network integration and recovery behavior to be evaluated before workload migration.
