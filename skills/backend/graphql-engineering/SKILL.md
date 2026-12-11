---
name: graphql-engineering
description: Design efficient and secure GraphQL schemas, resolvers, and operations.
---

# GraphQL Engineering

## Discovery
Confirm GraphQL server/client versions, schema ownership, authentication model, data sources, federation topology, and expected query complexity. Identify whether clients use persisted operations.

## Schema design
- Model domain concepts with clear object, input, enum, interface, and union types.
- Use nullability intentionally; understand how resolver errors propagate through non-null fields.
- Prefer explicit input types for mutations and return payloads that communicate outcomes.
- Use stable identifiers and consistent connection pagination for large collections.
- Avoid exposing internal database schemas directly as public API contracts.

## Resolver engineering
- Keep resolvers thin and move domain rules into testable services.
- Prevent N+1 data access with request-scoped batching/caching such as DataLoader.
- Bound concurrency and downstream calls; avoid unbounded fan-out.
- Keep mutations transactional where invariants span multiple writes.
- Make retried mutations idempotent where possible.

## Query safety and performance
- Enforce depth, complexity/cost, alias, batch, and request-size limits.
- Set execution timeouts and per-caller rate limits.
- Prefer persisted/allowlisted operations for trusted production clients where practical.
- Avoid returning unbounded lists; require pagination and maximum page sizes.
- Instrument resolver latency, error rates, query cost, and downstream saturation.

## Security
- Authenticate the request and authorize every resolver/data access against user, tenant, and resource.
- Do not rely on hiding fields in the client schema as authorization.
- Prevent object-level authorization failures and insecure direct object references.
- Avoid leaking stack traces, SQL details, or secrets in GraphQL error extensions.
- Review introspection exposure according to threat model; disabling it is not a substitute for authorization.
- Treat custom scalars and input coercion as validation boundaries.

## Federation and operations
- Define ownership and compatibility rules for subgraphs and shared entities.
- Validate schema composition and breaking changes in CI.
- Plan rollout and rollback across independently deployed services.
- Cache only with correct identity and authorization boundaries.

## Output expectations
Provide schema and resolver examples with version assumptions, query-cost controls, authorization tests, and migration implications. Do not deploy schema or resolver changes without approval.
