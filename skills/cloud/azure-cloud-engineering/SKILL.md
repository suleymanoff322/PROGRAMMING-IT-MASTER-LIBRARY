---
name: azure-cloud-engineering
description: Design secure, governed, and resilient workloads on Microsoft Azure.
---

# Microsoft Azure Cloud Engineering

## Architecture discovery
Confirm tenant, management-group/subscription structure, regions, workload criticality, data residency, compliance needs, and cost constraints. Separate production and non-production subscriptions where appropriate.

## Identity and governance
- Prefer managed identities and workload federation over stored credentials.
- Apply least privilege through Azure RBAC and scope assignments narrowly.
- Use privileged identity management and strong MFA for administrative roles where available.
- Govern resources with management groups, policies, tags, and naming standards.
- Review service principals, app registrations, role assignments, and credential expiry.

## Network and data protection
- Design VNets, subnets, NSGs, private endpoints, and routing to minimize public exposure.
- Use managed secret and key services; protect key access policies and rotation.
- Encrypt data in transit and at rest and define backup/retention requirements.
- Restrict storage account and database network access.
- Validate private DNS and identity integration when using private endpoints.

## Reliability and operations
- Choose availability zones/regions based on recovery objectives and service availability.
- Use Azure Monitor, Log Analytics, alerts, and application telemetry.
- Define backup, restore, failover, and incident response runbooks.
- Review quotas, service health, and dependency failure modes.

## Cost and delivery
- Use budgets, cost alerts, tags, and regular rightsizing reviews.
- Deploy through reviewed IaC and CI/CD with environment approval gates.
- Test policies and changes in non-production before broad rollout.

## Output expectations
State tenant/subscription assumptions, identity and network boundaries, resilience objectives, and cost risks. Never grant broad tenant roles or expose production resources without approval.
