---
name: selenium-automation
description: Develop maintainable cross-browser UI automation with Selenium WebDriver, explicit waits, page objects, and CI.
---

# Selenium Automation Engineering

## Purpose
Create stable browser automation for regression testing and supported cross-browser workflows.

## Architecture
Separate test intent from browser mechanics. Use Page Object or Screenplay-style abstractions only where they improve reuse and readability. Keep locators centralized and prefer stable IDs, accessible attributes, and meaningful selectors. Define browser/driver versions and environment requirements explicitly.

## Implementation workflow
1. Identify authorized user journeys and stable test data.
2. Create isolated WebDriver sessions with predictable capabilities and cleanup.
3. Use explicit waits for observable conditions; avoid fixed sleeps and implicit/explicit wait confusion.
4. Handle stale elements by understanding page lifecycle and re-querying stable locators.
5. Assert visible state and user outcomes.
6. Capture screenshots and logs on failure with privacy-aware retention.
7. Run tests across the required browser matrix and collect consistent reports.
8. Keep flaky tests visible and fix synchronization, data, or environment causes.

## Data and security
Use dedicated test accounts and synthetic data. Keep credentials in a managed secret store, never in source code or logs. Restrict browser sessions and artifacts to the test environment.

## CI checklist
Pin compatible browser/driver dependencies, use headless mode where suitable, isolate parallel test data, apply timeouts, publish reports, and prevent untrusted workflows from accessing secrets.

## Deliverables
Automation strategy, driver configuration, page abstractions, regression suite, CI guidance, and flakiness analysis.

## Safety boundary
Run only against systems and accounts explicitly authorized for testing. Avoid high-impact actions against production environments.
