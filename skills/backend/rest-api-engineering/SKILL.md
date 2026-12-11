---
name: rest-api-engineering
description: Design consistent, secure, evolvable HTTP APIs.
---

# REST API Engineering

## Design workflow
1. Identify consumers, business resources, latency/availability goals, data sensitivity, and compatibility constraints.
2. Model resource boundaries and invariants before choosing endpoints.
3. Define request/response schemas, error format, authentication, authorization, rate limits, and versioning policy.
4. Publish an OpenAPI contract and validate implementation against it.
5. Test success, validation, authorization, concurrency, retries, and failure behavior.

## HTTP semantics
- Use resource-oriented paths and standard methods: GET for safe reads, POST for creation/actions, PUT for replacement, PATCH for partial updates, DELETE for removal.
- Respect safe and idempotent method semantics; do not make GET mutate state.
- Return appropriate status codes and consistent structured errors. Avoid leaking stack traces or internal details.
- Use content negotiation and correct content types; validate body size and accepted media types.
- Use ETags or version fields for conditional updates where lost updates matter.

## Contract and evolution
- Define schemas, required/optional fields, bounds, formats, enums, and unknown-field behavior.
- Use cursor pagination for large or frequently changing datasets; define stable ordering and limits.
- Make retryable writes idempotent with idempotency keys and bounded retention.
- Avoid breaking changes; prefer additive evolution and explicit deprecation windows.
- Document rate limits, quotas, retry guidance, and correlation/request IDs.

## Security
- Authenticate callers and authorize every operation against the target resource and tenant.
- Validate input server-side; use allowlists for writable fields to prevent mass assignment.
- Apply request size limits, timeouts, rate limits, and abuse controls.
- Protect secrets and tokens; require TLS and safe CORS configuration.
- Avoid exposing sensitive fields in responses, logs, and error messages.
- Defend against SSRF when APIs fetch user-supplied URLs; constrain destinations and block internal metadata/private networks as appropriate.

## Reliability and observability
- Set bounded timeouts and concurrency limits for downstream calls.
- Use retries only for transient failures and only when safe; apply exponential backoff with jitter.
- Propagate trace/correlation identifiers and record latency, status, saturation, and dependency failures.
- Test contract compatibility and run integration tests against realistic dependencies.

## Output expectations
State protocol and framework assumptions, include example schemas and error responses, and call out compatibility and security implications. Never expose real credentials or deploy API changes without approval.
