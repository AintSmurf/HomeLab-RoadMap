# Infrastructure Administration and Automation

Linux administration uses SSH key-based access and Ansible. The monitoring setup includes exporter deployment and remote host administration. Application services are managed with Docker Compose on the Ubuntu host.

```mermaid
flowchart LR
    ADMIN[Administration environment] -->|SSH / Ansible| HOST[Linux hosts]
    HOST --> EXPORT[Monitoring exporters]
    HOST --> COMPOSE[Docker Compose administration]
    EXPORT --> PROM[Prometheus]
```

The available deployment record confirms Ansible and SSH usage, but does not establish a complete reproducible provisioning pipeline. Production inventories, credentials and host-specific deployment variables remain private.

The repository includes a lightweight Python documentation checker and a GitHub Actions workflow for relative Markdown links and selected sensitive-data patterns. These checks apply to repository content, not the running infrastructure.
