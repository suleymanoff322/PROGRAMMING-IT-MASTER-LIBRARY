# Audit: Jest Testing Engineering

- Origin: Original repository-authored skill.
- Scope: JavaScript/TypeScript testing and CI.
- Safety review: No unsafe execution or credential exposure guidance.
- Risk notes: Tests can mutate shared data or leave asynchronous handles running.
- Required controls: Isolated fixtures, secret-free logs, deterministic dependencies, and disposable integration environments.
- External execution: No tests are executed by this skill.
- Status: Draft; validate Jest configuration against the project's module system and toolchain.
