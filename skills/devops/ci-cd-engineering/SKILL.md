---
name: ci-cd-engineering
description: Design reliable continuous integration and delivery pipelines.
---

# CI/CD Engineering

## Pipeline design
Define build, test, security, package, deploy, and rollback stages. Make each stage reproducible, observable, and independently understandable. Keep development, staging, and production environments separated.

## Build and test
- Pin toolchain and dependency versions; use lockfiles and reproducible build inputs.
- Run formatting, linting, type checks, unit tests, integration tests, and critical end-to-end tests.
- Cache dependencies safely without allowing untrusted branches to poison trusted release caches.
- Publish immutable artifacts with checksums and provenance metadata.
- Fail fast on required checks and preserve useful diagnostics with secrets redacted.

## Security
- Use short-lived workload identity/OIDC where supported instead of long-lived cloud keys.
- Scope tokens to the minimum repository, environment, and operation permissions.
- Protect release branches and production environments with review and approval gates.
- Pin third-party pipeline actions/plugins to trusted immutable versions or commit SHAs.
- Treat pull-request code and artifacts as untrusted; do not expose production secrets to untrusted jobs.
- Scan dependencies, containers, IaC, and generated artifacts according to risk.

## Deployment and rollback
- Prefer progressive, canary, or blue-green deployments where appropriate.
- Add health checks and automatic stop conditions.
- Keep migrations backward-compatible across rolling deployments.
- Define rollback and forward-fix strategies; test them.
- Require explicit approval for production releases and destructive infrastructure changes.

## Reliability and governance
- Track lead time, deployment frequency, change failure rate, and recovery time.
- Monitor flaky tests and pipeline duration.
- Retain logs and artifacts according to policy; redact sensitive values.
- Document ownership, release permissions, and incident procedures.

## Output expectations
Provide pipeline stages, trust boundaries, required permissions, and rollback steps. Never expose production secrets to untrusted build contexts.
