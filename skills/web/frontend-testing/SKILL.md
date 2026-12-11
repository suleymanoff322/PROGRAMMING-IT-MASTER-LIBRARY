---
name: frontend-testing
description: Build reliable component, integration, accessibility, and end-to-end frontend tests.
---

# Frontend Testing Engineering

## Test strategy
Define critical user journeys, risk areas, supported browsers/devices, accessibility expectations, and release gates. Use a testing pyramid: many focused unit/component tests, targeted integration tests, and a smaller set of high-value end-to-end tests.

## Unit and component tests
- Test observable behavior and user-visible outcomes rather than implementation details.
- Cover rendering states, input validation, loading, empty, error, and success paths.
- Use realistic user interactions and accessible queries where possible.
- Mock only boundaries such as network or clock; avoid excessive mocking of internal behavior.
- Verify cleanup of subscriptions, timers, and event listeners.

## Integration and end-to-end tests
- Cover navigation, authentication states, forms, persistence, and key workflows.
- Prefer stable selectors based on roles, labels, and test IDs only when semantic selectors are unsuitable.
- Wait for explicit conditions rather than arbitrary sleeps.
- Isolate test data and reset state between tests.
- Use deterministic fixtures and control clocks/randomness where appropriate.
- Test important flows in representative browsers and viewport sizes.

## Accessibility and visual quality
- Combine automated accessibility checks with keyboard and screen-reader testing.
- Check focus order, dialog behavior, labels, errors, contrast, and reduced-motion behavior.
- Use visual regression selectively with stable fonts, data, and rendering environments.
- Treat snapshots as review aids, not a substitute for behavior assertions.

## Reliability and CI
- Track flaky tests and fix root causes rather than repeatedly rerunning them.
- Capture screenshots, traces, and logs on failure while redacting sensitive data.
- Run lint, type checks, unit tests, and critical browser tests in CI.
- Parallelize only when test data and environment isolation are safe.
- Keep secrets out of test artifacts and logs.

## Output expectations
Specify the framework and browser assumptions. Include meaningful assertions and explain what is mocked. Do not claim full coverage from passing tests alone.
