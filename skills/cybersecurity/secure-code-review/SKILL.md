---
name: secure-code-review
description: Review application code for common security weaknesses and practical remediations.
---

# Defensive Secure Code Review

## Review scope
Confirm repository, language/framework versions, intended functionality, threat model, sensitive data, and review boundaries. Review only code the user is authorized to assess.

## Review workflow
1. Understand architecture, entry points, trust boundaries, and data flow.
2. Identify authentication, authorization, input parsing, serialization, storage, and network boundaries.
3. Inspect high-risk changes first: identity, access control, cryptography, deserialization, file handling, and query construction.
4. Trace untrusted input to sensitive sinks.
5. Verify mitigations with focused tests and reproducible evidence.
6. Prioritize findings by exploitability, impact, and exposure.

## Common weakness classes
- Injection and unsafe query construction.
- Broken object-level authorization and tenant isolation.
- Authentication/session flaws and insecure recovery flows.
- Path traversal, unsafe file upload, and SSRF.
- Cross-site scripting, CSRF, and insecure CORS.
- Hard-coded secrets, weak cryptography, and unsafe random values.
- Insecure deserialization and unsafe dynamic execution.
- Missing rate limits, resource exhaustion, and sensitive logging.
- Vulnerable dependencies and unsafe build/release configuration.

## Reporting
For each finding, include affected component, evidence, security impact, severity rationale, safe reproduction context, and actionable remediation. Avoid including live secrets or personal data in reports.

## Validation
Use static analysis, dependency scanning, tests, and manual reasoning as complementary techniques. Confirm findings and false positives. Do not exploit production systems or access data beyond the authorized scope.

## Output expectations
Provide prioritized, evidence-based findings and remediation guidance. Do not claim that automated scanning alone establishes security.
