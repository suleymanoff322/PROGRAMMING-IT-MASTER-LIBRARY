---
name: pytest-automation
description: Build reliable Python test suites with pytest, fixtures, parametrization, mocking, coverage, and CI practices.
---

# pytest Automation Engineering

## Purpose
Create maintainable Python tests that provide fast feedback and trustworthy evidence about application behavior.

## Test strategy
Separate unit, integration, contract, end-to-end, and performance tests. Test public behavior and edge cases. Keep unit tests deterministic and isolate external services in integration tests. Define test data ownership, cleanup, and environment requirements.

## pytest workflow
1. Establish supported Python versions and a reproducible dependency environment.
2. Organize tests with clear names and consistent directory structure.
3. Use fixtures for reusable setup/teardown; choose fixture scope deliberately.
4. Use parametrization for input classes and boundary conditions.
5. Mock at external boundaries; avoid excessive mocking of internal logic.
6. Assert meaningful outcomes and error behavior, not incidental call sequences.
7. Mark slow, integration, network, and platform-specific tests; make network use opt-in.
8. Measure coverage as a diagnostic, not the sole definition of quality.
9. Run locally and in CI with clear reports and failure artifacts.

## Reliability
Eliminate shared mutable state and order dependence. Use controlled clocks, seeded randomness, and isolated temporary directories. Avoid arbitrary sleeps; use bounded polling for asynchronous behavior. Ensure teardown runs and test resources are cleaned up. Keep secrets out of test output and fixtures.

## CI checklist
Run lint/type checks, unit tests, selected integration tests, and suitable coverage thresholds. Pin or lock dependencies and surface reports. Do not run untrusted pull-request code with privileged secrets.

## Deliverables
Test plan, fixture conventions, sample tests, CI guidance, coverage report, and flaky-test remediation notes.

## Safety boundary
Tests must target owned or explicitly authorized systems. Destructive integration tests require disposable environments and explicit safeguards.
