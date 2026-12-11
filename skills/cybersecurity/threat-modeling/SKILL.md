---
name: threat-modeling
description: Identify assets, trust boundaries, threats, mitigations, and residual risks.
---

# Security Threat Modeling

## Scope and assets
Define system boundaries, deployment context, data flows, users, administrators, dependencies, and sensitive assets. Identify security and privacy requirements before proposing controls.

## Modeling workflow
1. Draw architecture and data-flow diagrams with trust boundaries.
2. Identify entry points, identities, privileges, and external dependencies.
3. Enumerate threats using a structured method such as STRIDE or attack trees.
4. Assess likelihood, impact, exploitability, and business consequence.
5. Select mitigations and assign owners.
6. Record residual risk, assumptions, and verification evidence.

## Threat categories
Consider spoofing, tampering, repudiation, information disclosure, denial of service, and elevation of privilege. Also consider supply-chain compromise, misconfiguration, insider threats, and operational failure.

## Mitigations
- Apply least privilege, strong authentication, authorization checks, and tenant isolation.
- Validate input and encode output at trust boundaries.
- Protect secrets, keys, and sensitive data throughout lifecycle.
- Use secure defaults, segmentation, logging, rate limits, and tested recovery.
- Prefer defense in depth and controls that can be verified.

## Validation and governance
Review threats when architecture, dependencies, data flows, or deployment changes. Link mitigations to tests, code reviews, monitoring, and incident runbooks. Do not treat a completed diagram as proof of security.

## Output expectations
Provide scope, assumptions, assets, trust boundaries, prioritized threats, mitigations, owners, and residual risks. Do not claim a system is secure solely because it has been threat-modeled.
