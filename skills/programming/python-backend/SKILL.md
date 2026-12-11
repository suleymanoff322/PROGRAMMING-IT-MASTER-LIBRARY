---
name: python-backend
description: Design Python backend services, REST APIs, validation, authentication integration, and database access.
---

# Python Backend Development

## Purpose
Help design and maintain Python backend services and APIs using frameworks such as FastAPI, Django, or Flask when appropriate.

## Workflow
1. Identify framework, Python version, deployment target, and API contract.
2. Inspect existing project structure before proposing changes.
3. Separate routing, business logic, persistence, and configuration.
4. Validate all external input at system boundaries.
5. Use parameterized queries or safe ORM APIs.
6. Add tests for success, validation, authorization, and failure cases.
7. Document migrations, configuration, and deployment assumptions.

## API practices
- Use appropriate HTTP methods and status codes.
- Keep response schemas consistent.
- Make pagination and filtering explicit.
- Apply authentication and authorization at the correct boundary.
- Avoid leaking stack traces, secrets, or internal implementation details.
- Use timeouts and bounded retries for outbound requests.
- Make state-changing endpoints safe against accidental duplicate submissions where needed.

## Data and configuration
- Keep credentials outside source control.
- Use environment-based configuration or a secret manager.
- Use database transactions for related writes.
- Plan schema migrations and rollback strategy.
- Avoid building SQL with string concatenation.

## Security
Follow least privilege, secure session/token handling, input validation, output encoding, dependency updates, and framework security guidance. Do not implement authentication cryptography from scratch.

## Output
State framework and version assumptions, provide route/schema examples, explain security implications, and include tests or verification steps.
