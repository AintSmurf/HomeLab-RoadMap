# Hosted Services

## Raspberry Pi 5

Ubuntu Server hosts Docker-based application workers, PostgreSQL, a personal website and the self-hosted Plane documentation environment. The application workloads include an automated trading system with persistent database state and external API dependencies. SSH and Docker Compose are used for service administration.

```mermaid
flowchart LR
    subgraph Host[Pi 5 / Ubuntu Server]
      APP[Application workers] --> DB[(PostgreSQL)]
      WEB[Personal website]
      PLANE[Plane]
      EXP[Host and container exporters]
    end
    APP --> EXT[External application APIs]
    EXP --> MON[Prometheus / Grafana]
```

Application workers depend on database access, DNS and outbound connectivity. The database and long-running workers make service continuity a constraint on network changes and future migrations.

## Raspberry Pi 4

The second Raspberry Pi runs Home Assistant separately from the application host. Integrations include Zigbee lighting, air conditioners and a Dreame robot vacuum. The Dreame integration was established using the appropriate regional service endpoint. Zigbee devices communicate through the Home Assistant Zigbee environment rather than the wireless IoT VLAN.

```mermaid
flowchart LR
    HA[Home Assistant] --> Z[Zigbee lighting]
    HA --> AC[Air conditioner integration]
    HA --> DR[Dreame integration]
```

Integration connectivity may depend on local or external services. The network diagram does not imply that all smart-home devices can operate offline.
