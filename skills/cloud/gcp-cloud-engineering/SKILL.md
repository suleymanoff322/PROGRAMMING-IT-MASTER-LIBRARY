---
name: gcp-cloud-engineering
description: Design secure, scalable, and observable workloads on Google Cloud.
---

# Google Cloud Platform Engineering

## Architecture discovery
Identify organization/folder/project hierarchy, regions, workload requirements, data classification, compliance constraints, and recovery objectives. Separate projects by environment and trust boundary.

## Identity and access
- Prefer service accounts with workload identity federation or attached identities over downloaded keys.
- Apply least-privilege IAM roles at the narrowest practical scope.
- Avoid primitive broad roles when granular predefined or custom roles are appropriate.
- Review service-account impersonation, key creation, and cross-project permissions.
- Enable organization policies and audit logging appropriate to the environment.

## Networking and data
- Design VPCs, subnets, firewall rules, routes, and private service access deliberately.
- Restrict public endpoints and use load balancers, identity-aware access, or private connectivity as appropriate.
- Encrypt data in transit and at rest; protect KMS key permissions and lifecycle.
- Store secrets in Secret Manager and restrict access by workload identity.
- Define backup, retention, deletion, and tested recovery procedures.

## Reliability and observability
- Select zones and regions based on availability and recovery objectives.
- Use Cloud Monitoring, Logging, Trace, and Error Reporting with meaningful alerts.
- Monitor quotas, capacity, service dependencies, and cost.
- Test failover, restore, and incident procedures.

## Cost and delivery
- Organize labels, budgets, and billing exports for ownership and analysis.
- Use reviewed Terraform or deployment pipelines with approval gates.
- Validate changes in isolated projects before production.

## Output expectations
State project/region assumptions, IAM and network boundaries, resilience strategy, and cost controls. Never create service-account keys or broad IAM grants without explicit approval.
