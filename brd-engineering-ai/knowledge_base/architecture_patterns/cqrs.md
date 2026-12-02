# Architecture Pattern: CQRS
## Description
Command operations that change state are separated from query models optimized for reads.
## Benefits
Read and write workloads can be optimized independently; read models can be tailored to user journeys.
## Trade-offs
More components, eventual consistency, and additional data synchronization logic.
## Suitable when
Read and write patterns differ significantly or read models are complex.
## Cautions
Do not introduce CQRS by default for ordinary CRUD applications.