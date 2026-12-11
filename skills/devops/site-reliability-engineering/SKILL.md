---
name: site-reliability-engineering
description: Improve service reliability through SLOs, error budgets, incident response, capacity planning, and resilient operations.
---

# Site Reliability Engineering

## Purpose
Apply measurable reliability practices to production services while balancing reliability, delivery speed, and operational cost.

## Service discovery
Identify service owners, critical user journeys, dependencies, data stores, traffic patterns, deployment model, and failure impact. Define user-visible reliability expectations before choosing infrastructure metrics.

## SLI and SLO workflow
1. Select indicators that reflect user experience, such as availability, latency, correctness, and freshness.
2. Define measurement windows, eligible events, exclusions, and aggregation rules.
3. Set SLO targets with product and service owners; document why each target matters.
4. Derive an error budget and define how it influences release and risk decisions.
5. Alert on meaningful error-budget consumption and user impact, not every transient metric fluctuation.
6. Review SLOs as usage, architecture, and business needs change.

## Reliability engineering
- Remove single points of failure where justified by impact and cost.
- Design graceful degradation, bounded retries, timeouts, backpressure, bulkheads, and circuit breakers.
- Make operations idempotent when retries are possible.
- Test backup restoration and disaster-recovery procedures against defined RPO/RTO.
- Perform capacity planning using measured demand and headroom.
- Use progressive delivery, canaries, health checks, and tested rollback.
- Maintain dependency maps and define behavior when each dependency fails.

## Incident management
Establish severity definitions, incident command roles, communication channels, escalation, evidence preservation, and recovery priorities. Run blameless post-incident reviews that identify contributing system conditions and track corrective actions to completion.

## Operational readiness checklist
Confirm service ownership, dashboards, actionable alerts, runbooks, on-call coverage, deployment rollback, backups, access controls, and dependency failure behavior.

## Deliverables
SLI/SLO specification, error-budget policy, dependency map, runbooks, capacity model, incident review, and reliability improvement backlog.

## Safety boundary
Do not execute production failover, traffic shifting, or destructive recovery actions without authorization and a verified rollback or restoration plan.
