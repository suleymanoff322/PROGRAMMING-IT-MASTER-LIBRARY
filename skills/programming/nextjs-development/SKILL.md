---
name: nextjs-development
description: Build Next.js applications with routing, rendering strategies, server/client boundaries, data fetching, and deployment.
---

# Next.js Development

## Purpose
Develop and maintain Next.js applications using the project's installed version and routing architecture.

## Workflow
1. Inspect Next.js version, App Router or Pages Router, runtime, and deployment platform.
2. Identify server and client component boundaries.
3. Choose rendering and caching behavior based on freshness, privacy, and performance requirements.
4. Validate route parameters, form input, and external data.
5. Keep secrets and privileged operations on the server.
6. Add loading, error, not-found, and empty states.
7. Test routes, data access, authorization, and production build behavior.

## Engineering rules
Do not assume APIs or caching defaults across Next.js versions. Keep client components minimal. Use server-side authorization for protected data. Avoid leaking environment secrets through public variables. Make cache invalidation and revalidation explicit for mutable data.

## Security
Validate redirects and URLs, protect state-changing actions, enforce authorization close to data access, and avoid exposing internal errors. Treat user-generated content as untrusted.

## Output
State the Next.js version and router assumptions, explain rendering/cache choices, provide implementation and verification steps.
