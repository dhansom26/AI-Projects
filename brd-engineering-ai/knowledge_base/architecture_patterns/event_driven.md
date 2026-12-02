# Architecture Pattern: Event-Driven Architecture
## Description
Components communicate by publishing and consuming events through a broker or event platform.
## Benefits
Loose coupling, asynchronous processing, buffering, and independent consumer scaling.
## Trade-offs
Eventual consistency, duplicate delivery, ordering, schema evolution, and operational complexity.
## Suitable when
Workflows involve asynchronous notifications, integrations, or high-volume event processing.
## Cautions
Use idempotent consumers, retries, dead-letter handling, correlation IDs, and schema governance.