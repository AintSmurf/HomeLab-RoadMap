# Infrastructure Observability

The monitoring environment uses Prometheus for metric collection, Grafana for visualization, node_exporter for host metrics and cAdvisor for Docker container metrics. Host exporters and the container exporter were brought into operation and metric visibility was confirmed during setup.

```mermaid
flowchart LR
    HOST[Linux host] --> NODE[node_exporter]
    DOCKER[Docker runtime] --> CAD[cAdvisor]
    NODE -->|Scrape| PROM[Prometheus]
    CAD -->|Scrape| PROM
    PROM -->|Query| GRAF[Grafana]
```

| Source | Metric scope |
| --- | --- |
| node_exporter | CPU, memory, filesystem and network metrics |
| cAdvisor | Container resource and runtime metrics |
| Prometheus | Time-series collection and queries |
| Grafana | Infrastructure dashboard visualization |

A cAdvisor deployment initially failed because its requested host port was already occupied. The service was subsequently brought into operation. The exact conflict resolution is not retained in the available record.

The current metrics stack is separate from centralized log collection. A durable cross-device logging pipeline and SIEM are not deployed.
