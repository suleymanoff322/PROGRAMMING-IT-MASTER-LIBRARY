---
name: python-automation
description: Build safe Python scripts for repetitive desktop, file, reporting, and operational workflows.
---

# Python Automation

## Purpose
Design reliable automation scripts and command-line tools for repetitive workflows.

## Workflow
1. Identify the manual process, inputs, outputs, permissions, and failure conditions.
2. Prefer standard-library tools where practical.
3. Add a dry-run mode for operations that change or delete data.
4. Validate paths and input data before acting.
5. Log useful progress without exposing secrets.
6. Make tasks repeatable and safe to retry.
7. Test with temporary sample data before real use.

## Design practices
- Use argparse for command-line arguments.
- Use pathlib for filesystem paths.
- Use csv, json, and configparser for structured data where suitable.
- Use logging instead of scattered print statements for operational scripts.
- Use timeouts for network operations.
- Handle partial failures and report which items succeeded or failed.
- Make output locations explicit.
- Avoid hardcoded machine-specific paths.

## Safety
- Never run a destructive action without clear user intent and a backup or dry-run where feasible.
- Do not recursively delete or overwrite broad paths based on untrusted input.
- Do not disable security controls to make automation work.
- Do not store passwords, API keys, or tokens in source code.
- Inspect downloaded scripts before execution.
- Ask before sending messages, submitting forms, or changing remote systems.

## Output
Provide setup requirements, exact invocation examples, expected output, recovery guidance, and limitations.
