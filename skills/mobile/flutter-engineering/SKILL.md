---
name: flutter-engineering
description: Build cross-platform applications with Flutter and Dart using robust architecture.
---

# Flutter Engineering

## Project discovery
Confirm Flutter and Dart versions, target platforms, state-management approach, backend contracts, native integrations, and accessibility needs. Review breaking changes before SDK upgrades.

## Architecture
- Separate presentation, domain, and data layers where complexity justifies it.
- Choose one consistent state-management approach and document ownership and lifecycle.
- Keep widgets focused and extract reusable components with clear inputs.
- Use immutable state where practical and model loading, empty, success, and error states.
- Keep platform-specific code behind narrow interfaces.

## UI and performance
- Build adaptive layouts for phone, tablet, desktop, and web where targeted.
- Support text scaling, semantics, focus, keyboard navigation, and reduced motion.
- Avoid unnecessary rebuilds; profile before optimizing.
- Manage controllers, streams, and subscriptions with correct lifecycle disposal.
- Test frame performance on representative physical devices.

## Data and platform integration
- Validate API responses and handle timeouts, cancellation, offline state, and retries.
- Keep secrets server-side; protect sensitive local data using platform-appropriate secure storage.
- Request platform permissions contextually and handle denial or revocation.
- Define deep-link, notification, and background-task behavior per platform.

## Quality and delivery
- Use Dart analysis, formatting, unit/widget/integration tests, and CI.
- Test navigation, state restoration, accessibility, localization, and platform-specific behavior.
- Review plugin maintenance, native permissions, licenses, and transitive dependencies.
- Separate development, staging, and production configuration; use staged rollout.

## Output expectations
State SDK and plugin assumptions, explain platform-specific limitations, and include tests for critical flows. Do not imply identical behavior across all platforms without verification.
