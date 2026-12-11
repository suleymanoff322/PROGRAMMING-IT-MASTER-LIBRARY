---
name: fastapi-backend
description: Build typed, validated, asynchronous Python APIs with FastAPI.
---

# FastAPI Backend Engineering

## Workflow
Confirm Python and FastAPI versions, ASGI server, data stores, authentication provider, concurrency model, and deployment target. Keep framework-specific behavior version-aware.

## Application design
- Organize routers, schemas, dependencies, domain services, and persistence adapters into clear modules.
- Use Pydantic models for request and response validation; expose only intended response fields.
- Use dependency injection for shared resources, authentication, and request-scoped context.
- Keep business rules outside route handlers so they can be tested independently.
- Manage startup/shutdown resources with supported lifespan mechanisms.

## Async and performance
- Use async endpoints for genuinely asynchronous I/O; do not call blocking libraries on the event loop.
- Use thread pools or synchronous endpoints for blocking work where appropriate.
- Bound database pools, outbound concurrency, request sizes, and timeouts.
- Avoid unbounded background tasks in web workers; use a durable task system for critical work.
- Profile before optimizing and monitor event-loop latency.

## Security
- Validate and authorize every request; authentication alone does not grant resource access.
- Use maintained OAuth2/OIDC libraries and validate token issuer, audience, signature, and expiry.
- Store secrets outside source control; require TLS and safe CORS settings.
- Apply rate limits and payload limits; avoid leaking exception details.
- Validate outbound URLs and destinations to mitigate SSRF.
- Do not expose internal ORM objects or sensitive fields in response schemas.

## Testing and operations
- Test route contracts, dependency overrides, auth failures, tenant isolation, and validation edge cases.
- Use TestClient or async test tooling appropriate to the application.
- Publish OpenAPI intentionally; review schema changes for compatibility.
- Configure structured logs, tracing, health checks, graceful shutdown, and deployment rollback.

## Output expectations
Provide typed examples and tests with explicit version assumptions. Never deploy or alter production data without approval.
