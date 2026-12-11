---
name: aws-cloud-engineering
description: Design secure and reliable workloads on Amazon Web Services.
---

# AWS Cloud Engineering

## Architecture discovery
Identify account structure, regions, workloads, availability targets, data classification, compliance obligations, and cost constraints. Use separate accounts for meaningful environment and workload boundaries.

## Identity and access
- Prefer IAM roles and temporary credentials over long-lived access keys.
- Apply least privilege with scoped policies, permission boundaries, and service roles.
- Protect root access with MFA and avoid routine root use.
- Review trust policies, cross-account access, and public resource policies.
- Use centralized identity and audit logging appropriate to the organization.

## Networking and data
- Design VPCs, subnets, routes, security groups, and network ACLs with minimal exposure.
- Keep data stores private unless public access is explicitly required and protected.
- Encrypt data in transit and at rest; manage key policies and rotation deliberately.
- Store secrets in managed secret services and avoid embedding them in images or user data.
- Define backup, replication, retention, and tested restore procedures.

## Reliability and operations
- Design for availability zones and regional failure according to recovery objectives.
- Use health checks, autoscaling, queues, and managed services where they reduce operational risk.
- Monitor CloudWatch metrics/logs, service quotas, and dependency health.
- Define incident response, change management, and disaster recovery exercises.

## Cost governance
- Apply tags, budgets, anomaly alerts, and ownership metadata.
- Review data transfer, idle resources, storage lifecycle, and commitment trade-offs.
- Validate estimated costs before high-impact deployments.

## Output expectations
State region/account assumptions, IAM boundaries, network exposure, resilience design, and cost considerations. Never create public access or modify production IAM without approval.
