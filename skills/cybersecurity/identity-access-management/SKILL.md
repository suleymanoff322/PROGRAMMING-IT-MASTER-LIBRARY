---
name: identity-access-management
description: Design secure identity, authentication, authorization, federation, privileged access, and account lifecycle controls.
---

# Identity and Access Management Engineering

## Purpose
Design identity and access controls that ensure the right principal receives the minimum required access for the required duration.

## Identity architecture
Inventory human users, service identities, workloads, devices, external partners, and privileged roles. Define authoritative identity sources, lifecycle owners, trust boundaries, and federation requirements.

## Core controls
- Prefer phishing-resistant MFA for privileged and high-risk access where supported.
- Use modern federation and protocol implementations; validate issuer, audience, signature, expiry, nonce, and redirect URI as applicable.
- Separate authentication from authorization; enforce authorization at the resource/API boundary.
- Apply least privilege, role clarity, separation of duties, and time-bound elevation.
- Use managed workload identities instead of embedded long-lived credentials where possible.
- Establish joiner/mover/leaver processes and prompt access revocation.
- Protect recovery flows, enrollment, session refresh, and account linking against takeover.
- Maintain emergency access with monitoring, strong custody, and periodic testing.

## Review workflow
1. Map roles to business tasks and data sensitivity.
2. Review privileged groups, stale accounts, dormant tokens, service principals, and excessive grants.
3. Validate conditional access and session policies against threat scenarios.
4. Test provisioning, deprovisioning, recovery, and emergency procedures.
5. Audit authentication and authorization events while minimizing sensitive log content.
6. Re-certify access periodically with accountable owners.

## Application design
Use deny-by-default authorization, server-side object-level checks, secure session handling, short-lived tokens where appropriate, CSRF protection for cookie-based flows, and safe logout/revocation semantics. Do not rely on UI hiding as an access control.

## Deliverables
Identity architecture, role matrix, privileged-access policy, lifecycle runbook, federation configuration review, and access recertification report.

## Safety boundary
Only administer identity systems with explicit authorization. Do not share passwords, recovery codes, private keys, or live tokens. Organization-wide access changes require change approval and tested emergency recovery.
