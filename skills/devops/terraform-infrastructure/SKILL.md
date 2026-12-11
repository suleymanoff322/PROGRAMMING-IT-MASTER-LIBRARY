---
name: terraform-infrastructure
description: Provision cloud infrastructure with Terraform using safe state and change management.
---

# Terraform Infrastructure Engineering

## Discovery and design
Confirm Terraform version, provider versions, cloud account/project, backend, state ownership, environment strategy, and resource criticality. Pin providers and modules deliberately.

## Configuration quality
- Use reusable modules with clear inputs, outputs, validation, and documented ownership.
- Separate environments and avoid hard-coded credentials or sensitive values.
- Use data sources and locals carefully; keep configuration readable and reviewable.
- Define resource dependencies explicitly only when Terraform cannot infer them.
- Apply naming, tagging, network, encryption, and identity standards consistently.

## State safety
- Use a remote backend with encryption, access control, locking, and versioning where supported.
- Treat state as sensitive; it can contain secrets and resource metadata.
- Never commit state files or credentials to source control.
- Restrict state access to authorized operators and separate environments.
- Back up state and document recovery procedures.

## Plan and apply
- Run fmt, validate, lint/security checks, and plan in CI.
- Review plan output for replacement, deletion, privilege expansion, public exposure, and data loss.
- Apply only reviewed plans in the intended workspace/environment.
- Avoid broad auto-approve in production; require human approval for destructive or high-impact changes.
- Use import, moved, and removed blocks carefully to preserve resource ownership.

## Security and operations
- Use short-lived identity federation where available.
- Apply least-privilege IAM and secure network defaults.
- Scan modules and provider changes; verify source provenance.
- Detect drift and define an approved reconciliation process.
- Keep secrets out of outputs and logs; mark sensitive values but do not mistake masking for encryption.

## Output expectations
State provider/version assumptions and show plan review and rollback considerations. Never apply destructive changes without explicit approval and recoverable state.
