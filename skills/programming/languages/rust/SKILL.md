---
name: rust
description: Develop reliable Rust applications using ownership, borrowing, explicit error handling, and Cargo tooling.
---

# Rust Development

## Purpose
Develop reliable Rust applications using ownership, borrowing, explicit error handling, and Cargo tooling.

## Engineering workflow
1. Confirm language/runtime version, platform, project structure, and constraints.
2. Inspect existing conventions and dependencies before changing code.
3. Prefer simple, idiomatic, maintainable designs.
4. Validate external input and handle expected failures explicitly.
5. Add tests for normal behavior, edge cases, and failure paths.
6. Use compiler, formatter, linter, and test tools appropriate to the project.
7. Report assumptions and only claim checks that were actually performed.

## Language-specific practices
Confirm Rust edition and crate configuration. Use ownership and borrowing to express lifetimes, prefer Result for recoverable errors, and use Option for optional values. Avoid unnecessary cloning and unsafe blocks. If unsafe is required, document invariants and minimize scope. Run formatting, clippy, and tests when available. Audit dependencies and do not execute unknown build scripts without review.

## Security and reliability
Use least privilege, keep credentials out of source control, review dependencies, and avoid executing untrusted scripts. Explain destructive operations before suggesting them. Treat files, network responses, and user input as untrusted. Prefer reproducible builds and documented environment requirements.

## Output expectations
Provide concise implementation guidance, version assumptions, examples, tests or verification steps, and known limitations.
