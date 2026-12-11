---
name: software-architecture-engineering
description: Design software architecture using explicit requirements, quality attributes, boundaries, trade-offs, and evolutionary decision records.
---

# Software Architecture Engineering

## Purpose
Guide architecture decisions that are understandable, testable, secure, and appropriate to product constraints.

## Discovery
Identify users, business capabilities, system boundaries, external dependencies, data ownership, and functional requirements. Record quality attributes: availability, performance, security, privacy, maintainability, scalability, and cost. Quantify important goals such as latency, recovery objectives, and expected load. Capture regulatory, deployment, team, and legacy constraints.

## Architecture workflow
1. Define context and system-boundary diagrams.
2. Decompose around cohesive business capabilities and stable interfaces.
3. Choose an architecture style based on requirements: modular monolith, layered, hexagonal/ports-and-adapters, event-driven, or services.
4. Define component responsibilities, contracts, data ownership, failure modes, and dependency direction.
5. Specify identity, authorization, secrets handling, encryption, audit, and threat boundaries.
6. Design observability, deployment, rollback, backup, and disaster recovery.
7. Validate risky assumptions with prototypes, load tests, security reviews, and architecture fitness functions.
8. Record decisions and rejected alternatives in Architecture Decision Records (ADRs).
9. Revisit decisions when constraints or evidence change.

## Design principles
Favor high cohesion, explicit boundaries, loose coupling, stable contracts, dependency inversion, and simple solutions. Avoid distributed systems unless independent deployment, scaling, ownership, or resilience justify their operational cost.

## Review checklist
Are boundaries and ownership clear? Are dependencies and failure propagation understood? Are data consistency and migrations explicit? Are authorization and trust boundaries enforced server-side? Can the system be observed and recovered? Are cost and operational complexity acceptable?

## Deliverables
Context/container diagrams, component and deployment views, ADRs, interface contracts, threat model, and operational-readiness checklist.

## Safety boundary
Diagrams and generated code are not proof of security. Production-impacting architecture changes require review, migration planning, and rollback.
