# ADR-0002 — Separate Architecture and Operational Records

**Status:** Adopted

## Decision

Maintain detailed operational configuration in self-hosted Plane and private configuration storage. Publish sanitized architecture, implementation summaries and incident outcomes in GitHub.

## Rationale

Operational records contain addressing, credentials, interface details and recovery information that are not necessary for understanding the public architecture. Separating these records reduces disclosure risk while preserving maintainability. The tradeoff is that deployment changes require reconciliation across both documentation sources.
