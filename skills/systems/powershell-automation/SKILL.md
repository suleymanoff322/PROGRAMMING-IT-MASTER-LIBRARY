---
name: powershell-automation
description: Write maintainable PowerShell automation with safe parameter handling, error control, remoting boundaries, testing, and logging.
---

# PowerShell Automation Engineering

## Purpose
Create predictable PowerShell scripts for administration and automation while reducing accidental changes and privilege misuse.

## Script design
- Use approved PowerShell versions and modules; document compatibility assumptions.
- Define parameters with types, validation, defaults, and clear help.
- Separate discovery/read operations from state-changing operations.
- Use focused functions and structured output objects.
- Apply intentional error handling and preserve actionable error context.
- Use WhatIf/Confirm support for high-impact functions where appropriate.
- Log actions without recording credentials, tokens, or unnecessary personal data.

## Safe execution workflow
1. Identify target environment, account context, scope, and expected effect.
2. Inspect the script and imported modules before execution.
3. Validate targets and parameters before loops or bulk operations.
4. Test against mocks, local fixtures, or a disposable environment.
5. Use least privilege and avoid unrestricted remoting.
6. Use dry-run or WhatIf mode where supported.
7. Apply changes in small batches with stop conditions and rollback.
8. Verify resulting state and preserve execution evidence.

## Reliability and testing
Use Pester for unit and integration tests. Mock external commands and APIs at boundaries. Test invalid input, permission errors, partial failure, retries, and idempotency. Keep tests isolated from production directories and tenants.

## Security
Use managed identity or approved secret stores for non-interactive authentication. Never hardcode credentials or disable execution controls as a convenience. Validate external input before using it in paths, queries, or command arguments.

## Deliverables
Script specification, parameter help, functions, Pester tests, execution log format, dry-run results, and rollback guidance.

## Safety boundary
Domain-wide policy updates, mass account changes, remote restarts, destructive file operations, and production modifications require explicit human approval.
