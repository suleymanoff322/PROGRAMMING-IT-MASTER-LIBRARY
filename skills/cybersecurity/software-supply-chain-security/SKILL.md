---
name: software-supply-chain-security
description: Protect software dependencies, build systems, artifacts, provenance, and release pipelines against supply-chain risk.
---

# Software Supply Chain Security

## Purpose
Reduce risk across source code, dependencies, build infrastructure, artifacts, and software distribution.

## Inventory and threat model
Identify repositories, package managers, registries, build runners, deployment targets, maintainers, release credentials, and critical dependencies. Consider account compromise, malicious updates, dependency confusion, typosquatting, build tampering, and artifact substitution.

## Controls
1. Pin or constrain dependencies and use lockfiles with integrity verification.
2. Prefer trusted registries and verified package publishers; review new or transitive dependencies.
3. Scan dependencies and prioritize fixes by exploitability, reachability, and impact.
4. Generate and retain Software Bills of Materials (SBOMs) for release artifacts where appropriate.
5. Protect source branches, review rules, CI identities, and runner isolation.
6. Use short-lived, narrowly scoped CI credentials and avoid exposing secrets to untrusted pull requests.
7. Produce reproducible or verifiable builds where feasible.
8. Sign release artifacts and verify signatures/provenance at deployment boundaries where supported.
9. Restrict artifact publishing and deployment permissions; separate build and release authority.
10. Monitor advisories, revoke compromised credentials, and define dependency incident response.

## Review workflow
Trace a release from source revision through dependencies, build environment, artifact digest, signing identity, registry, and deployment. Verify that each stage has an owner, evidence, and minimal permissions.

## Deliverables
Threat model, dependency policy, SBOM, provenance record, CI permission matrix, release verification procedure, and incident runbook.

## Safety boundary
Perform analysis only on authorized repositories and artifacts. Do not publish unreviewed code or modify production trust roots without explicit approval.
