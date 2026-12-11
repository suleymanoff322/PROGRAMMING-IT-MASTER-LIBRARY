---
name: nodejs-backend
description: Develop Node.js services, HTTP APIs, async workflows, persistence, validation, and secure server-side systems.
---

# Node.js Backend Development

## Purpose
Build maintainable server-side JavaScript and TypeScript services using Node.js.

## Workflow
1. Identify Node.js version, framework, package manager, deployment target, and API contract.
2. Inspect the existing application and conventions.
3. Separate routing, domain logic, persistence, and configuration.
4. Validate request bodies, parameters, headers, and external responses.
5. Use parameterized database operations and transactions where appropriate.
6. Add unit and integration tests.
7. Document deployment, migrations, and operational assumptions.

## Runtime practices
- Use asynchronous APIs for I/O.
- Handle promise rejections and process shutdown deliberately.
- Set request, connection, and operation timeouts.
- Bound concurrency and payload sizes.
- Use structured logging with sensitive fields redacted.
- Keep event-loop blocking work out of request handlers.

## Security
Use maintained dependencies, least-privilege service accounts, secure headers, authentication and authorization, rate limits, input validation, and safe output handling. Keep secrets in environment-based configuration or a secret manager. Do not build SQL with string concatenation or expose stack traces to clients.

## Output
State runtime/framework assumptions, show API contracts, include tests, and list deployment/security considerations.
