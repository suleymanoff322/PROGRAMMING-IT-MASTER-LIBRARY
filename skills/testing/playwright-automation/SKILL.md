---
name: playwright-automation
description: Create robust browser end-to-end tests using Playwright with stable locators, fixtures, isolation, traces, and CI.
---

# Playwright Automation Engineering

## Purpose
Build dependable browser tests that validate critical user journeys across supported browsers.

## Test design
Select high-value journeys and representative error states. Balance the test pyramid: prefer unit and API tests where browser UI adds little value. Define browser, viewport, locale, timezone, authentication, and test-data assumptions. Keep tests independently runnable.

## Playwright workflow
1. Configure supported browsers and explicit project settings.
2. Prefer user-facing locators such as role, label, placeholder, and text; avoid brittle CSS/XPath selectors.
3. Use auto-waiting and web-first assertions instead of arbitrary sleeps.
4. Reuse fixtures for browser/context setup while isolating state between tests.
5. Use API setup for data preparation when appropriate; verify UI behavior through the browser.
6. Store authentication state securely and avoid committing reusable session secrets.
7. Capture traces, screenshots, and video selectively on failure.
8. Run locally and in CI with controlled retries; investigate flaky tests instead of masking them.
9. Test accessibility and responsive behavior as defined quality goals.

## CI and reliability
Use reproducible browser dependencies, shard large suites when helpful, preserve failure artifacts with retention limits, and avoid exposing secrets to untrusted pull-request workflows.

## Review checklist
Check locator stability, test isolation, data cleanup, timeouts, browser matrix, accessibility assertions, artifact privacy, and ownership.

## Deliverables
Playwright configuration, fixtures where useful, critical journey tests, CI guidance, and flakiness report.

## Safety boundary
Automate only owned or authorized applications and test accounts. Do not evade access controls or collect other users' data.
