---
name: express-nodejs-backend
description: Build secure, observable Node.js services using Express.
---

# Express and Node.js Backend Engineering

## Workflow
Identify Node.js LTS version, Express major version, module system, package manager, deployment platform, and API contract. Pin dependencies and review upgrade notes.

## Service structure
- Separate routing, validation, authentication, domain services, persistence, and error handling.
- Keep route handlers small and avoid business logic duplication.
- Validate inputs at trust boundaries with explicit schemas and limits.
- Use async error propagation and a centralized error handler; do not expose stack traces to clients.
- Keep configuration external and validate required environment variables at startup.

## Runtime and performance
- Do not block the event loop with CPU-heavy work; use worker threads or separate workers where appropriate.
- Bound request bodies, concurrency, connection pools, and outbound timeouts.
- Handle process shutdown gracefully and stop accepting requests before closing resources.
- Avoid unhandled promise rejections and uncaught exceptions; use a process supervisor and restart policy.
- Measure event-loop delay, memory, latency, error rates, and dependency saturation.

## Security
- Use TLS at the edge and configure proxy trust deliberately.
- Apply secure headers, restrictive CORS, rate limiting, and request-size limits.
- Authenticate and authorize every resource operation; prevent IDOR and cross-tenant access.
- Use parameterized database access and safe output encoding.
- Validate redirect targets and outbound URLs to mitigate open redirects and SSRF.
- Keep secrets out of logs and source control; use least-privilege service credentials.
- Review dependencies and lockfiles; patch known vulnerabilities.

## Testing and delivery
- Test routes, schemas, auth, error paths, and rate limits.
- Add integration tests with isolated test services.
- Run linting, type checking where used, dependency audit, and tests in CI.
- Use structured logs, trace IDs, health/readiness endpoints, and rollback procedures.

## Output expectations
State runtime/framework versions, include negative security tests, and explain operational trade-offs. Never weaken production security or deploy without approval.
