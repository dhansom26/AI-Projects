# Architecture Pattern: Microservices
## Description
The application is decomposed into independently deployable services aligned to business capabilities.
## Benefits
Independent deployment and scaling; clear service ownership; technology flexibility.
## Trade-offs
Distributed-system complexity, network failures, observability needs, data consistency challenges, and higher platform overhead.
## Suitable when
Capabilities have distinct scaling or release needs and teams can own services end to end.
## Cautions
Avoid splitting into services without clear domain boundaries or operational maturity.