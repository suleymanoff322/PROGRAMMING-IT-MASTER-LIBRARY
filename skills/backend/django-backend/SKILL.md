---
name: django-backend
description: Build secure, maintainable Django applications and APIs.
---

# Django Backend Engineering

## Workflow
Confirm supported Python/Django versions, database, deployment model, authentication requirements, and workload. Use a maintained Django release and review its official release notes before upgrades.

## Project structure
- Separate project configuration from reusable apps and domain services.
- Keep settings environment-specific; load secrets from a secret manager or protected environment.
- Use Django's ORM for ordinary data access and explicit transactions for multi-write invariants.
- Keep views/controllers thin; put domain behavior in services or model methods with clear boundaries.
- Use migrations as versioned schema changes; review generated SQL and test forward and rollback paths.

## Security
- Keep DEBUG disabled in production and configure ALLOWED_HOSTS, trusted origins, secure cookies, and HTTPS correctly.
- Retain CSRF protection for cookie-authenticated browser flows.
- Use Django's password hashing and authentication facilities; do not implement password storage yourself.
- Enforce object- and tenant-level authorization in server-side querysets and services.
- Validate uploads, request sizes, serializers/forms, and outbound URL fetches.
- Protect admin routes, rotate SECRET_KEY appropriately, and never commit credentials.

## Performance and reliability
- Inspect query counts; use select_related/prefetch_related to address N+1 patterns.
- Add indexes based on query plans and measured workloads.
- Use caching with explicit invalidation and tenant-aware keys.
- Move slow, retryable work to a task queue; make tasks idempotent.
- Configure health checks, structured logs, metrics, timeouts, and database connection limits.

## Testing and delivery
- Test permissions, CSRF, validation, migrations, and critical workflows.
- Use Django's test client and transaction-aware tests where needed.
- Run checks, tests, dependency/security scans, and migration review in CI.
- Deploy with a rollback plan and never run destructive migrations without approval.

## Output expectations
State Django/Python versions and deployment assumptions. Include tests for security-sensitive behavior and explain migration risk.
