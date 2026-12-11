---
name: jest-automation
description: Build maintainable JavaScript and TypeScript test suites with Jest, mocks, coverage, async tests, and CI.
---

# Jest Testing Engineering

## Purpose
Design fast and reliable tests for JavaScript and TypeScript applications using Jest.

## Test strategy
Separate unit, integration, component, contract, and end-to-end tests. Prioritize observable behavior, boundary cases, error handling, and regressions. Keep test setup proportionate to project architecture.

## Jest workflow
1. Configure the supported Node.js version, module system, TypeScript transform, and environment.
2. Organize suites by feature or module with descriptive test names.
3. Use before/after hooks and setup files sparingly; make resource ownership clear.
4. Use parameterized tests for input matrices and edge cases.
5. Mock external boundaries such as network clients, clocks, and filesystem access; restore mocks after each test.
6. Test promises and async behavior with awaited assertions and controlled timers.
7. Use snapshot tests only for stable, reviewable output; avoid updating snapshots just to silence failures.
8. Measure branch and line coverage, then inspect untested critical behavior.
9. Run focused tests during development and the complete suite in CI.

## Reliability
Avoid shared global state, order dependence, nondeterministic randomness, uncontrolled network access, and arbitrary sleeps. Use temporary directories and deterministic fixtures. Ensure tests clean up timers and open handles.

## CI checklist
Run formatting/lint, type checks, unit and integration tests, and coverage reporting. Lock dependencies and protect secrets from untrusted workflow contexts.

## Deliverables
Jest configuration, test conventions, representative suites, CI guidance, and coverage/flakiness review.

## Safety boundary
Tests should use synthetic data and authorized endpoints. Destructive integration tests must be restricted to disposable environments.
