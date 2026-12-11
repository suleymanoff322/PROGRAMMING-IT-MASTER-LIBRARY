---
name: firebase-engineering
description: Build secure Firebase applications with Authentication, Firestore, Realtime Database, Storage, and Cloud Functions.
---

# Firebase Engineering

## Purpose
Use this skill to design Firebase-backed applications, model data, secure client access, implement backend logic, and operate deployments responsibly.

## Architecture discovery
Identify products in use (Authentication, Cloud Firestore, Realtime Database, Storage, Cloud Functions, Hosting, App Check, Analytics), client platforms, region, billing plan, and environment separation. Confirm whether the system uses Firestore or Realtime Database; their query, indexing, and consistency models differ.

## Data modeling
- Model around access patterns and query requirements, not only object-oriented domain entities.
- In Firestore, account for document and collection boundaries, query limitations, composite indexes, document size limits, and read/write costs.
- Use subcollections for unbounded child collections rather than growing arrays inside a single document.
- Denormalize selectively to support common reads; define how duplicated data is updated and reconciled.
- Use server timestamps for authoritative event times and stable document IDs where appropriate.
- In Realtime Database, structure paths to minimize over-fetching and avoid deeply nested, broad reads.

## Security rules
- Deny by default and grant only the minimum required access.
- Treat client-side validation as usability, not a security boundary.
- Write rules that verify authentication, ownership, tenant membership, allowed fields, field types, and permitted state transitions.
- Test rules with the Firebase Emulator Suite, including unauthenticated, cross-user, cross-tenant, malformed, and boundary cases.
- Never ship service-account private keys or Admin SDK credentials in client applications.
- Remember that Admin SDK/server environments can bypass client security rules; enforce authorization in trusted backend code too.
- Use App Check as an additional abuse-reduction layer, not a replacement for authorization.

## Authentication and identity
- Select providers and session behavior based on threat model and user experience.
- Validate identity tokens in trusted services using supported Admin SDKs.
- Define account linking, email verification, MFA, session revocation, and account deletion flows.
- Avoid trusting user-controlled custom claims; set privileged claims only from trusted administrative code.

## Backend functions and events
- Design Cloud Functions to be idempotent because event delivery and retries can result in repeated processing.
- Set timeouts, memory, concurrency, region, and retry policies intentionally.
- Validate payloads and enforce authorization at every callable or HTTP boundary.
- Avoid recursive event triggers; use explicit state transitions and loop guards.
- Keep secrets in supported secret-management facilities, not source code or client bundles.
- Make external side effects retry-safe using idempotency keys or an outbox-style design.

## Storage and deployment
- Restrict Storage access by identity, path, content type, and size; do not trust file extensions alone.
- Separate dev, staging, and production Firebase projects.
- Review indexes, rules, function configuration, quotas, billing alerts, and rollback strategy before deployment.
- Use emulators and automated tests before publishing rules or functions.
- Monitor function errors, latency, quota use, authentication failures, and unexpected cost growth.

## Privacy and compliance
- Minimize personal data, define retention/deletion behavior, and avoid logging tokens or sensitive payloads.
- Document data region and cross-border processing requirements for the application.
- Treat analytics and crash reports as data collection requiring appropriate disclosure and configuration.

## Output expectations
Provide rules and code with the target product and SDK version stated. Include emulator tests for security-sensitive rules and explain server-side authorization boundaries. Never publish rules, deploy functions, delete data, or modify production resources without explicit authorization.
