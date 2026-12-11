---
name: github-actions-engineering
description: Create secure and maintainable GitHub Actions workflows.
---

# GitHub Actions Engineering

## Workflow design
Define events, branch filters, job dependencies, runners, artifacts, environments, and approval requirements. Use least privilege for every workflow and job.

## Permissions and trust
- Set explicit top-level and job-level GITHUB_TOKEN permissions; default to read-only and grant only required scopes.
- Pin third-party actions to full commit SHAs and review source, maintainers, releases, and transitive behavior.
- Do not run untrusted pull-request code with write-capable tokens or production secrets.
- Use pull_request_target only with a clear threat model; never check out and execute untrusted head code in a privileged context.
- Prefer OIDC federation and short-lived cloud credentials over stored long-lived keys.
- Protect environments and secrets with required reviewers and branch restrictions.

## Workflow quality
- Use concurrency groups to prevent conflicting deployments and cancel obsolete runs where safe.
- Set timeouts and bounded retries.
- Cache dependencies using keys that include lockfiles and trusted context.
- Pass data between jobs through validated artifacts; do not trust arbitrary artifact content.
- Use reusable workflows with pinned references and documented input/output contracts.
- Quote expressions and shell variables safely; avoid constructing shell commands from untrusted input.

## Validation
- Test workflow syntax and event behavior in a safe repository.
- Inspect permissions, expression injection risks, artifact trust, and secret exposure.
- Verify deployment conditions and rollback behavior.
- Review workflow changes as production code.

## Output expectations
Explain event triggers, token permissions, action pinning, and trust boundaries. Never recommend exposing secrets to forked pull requests or running untrusted content in privileged workflows.
