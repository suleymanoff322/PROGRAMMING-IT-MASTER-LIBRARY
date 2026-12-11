---
name: c
description: Write portable, safe C with explicit memory ownership, careful pointer use, and compiler diagnostics.
---

# C Programming

## Purpose
Write portable, safe C with explicit memory ownership, careful pointer use, and compiler diagnostics.

## Engineering workflow
1. Confirm language/runtime version, platform, project structure, and constraints.
2. Inspect existing conventions and dependencies before changing code.
3. Prefer simple, idiomatic, maintainable designs.
4. Validate external input and handle expected failures explicitly.
5. Add tests for normal behavior, edge cases, and failure paths.
6. Use compiler, formatter, linter, and test tools appropriate to the project.
7. Report assumptions and only claim checks that were actually performed.

## Language-specific practices
Confirm C standard and target platform. Use clear ownership rules, initialize variables, check allocation and I/O results, validate buffer lengths, and prefer bounded operations. Avoid buffer overflows, use-after-free, double-free, integer overflow, and undefined behavior. Compile with strong warnings and use sanitizers/static analysis where available. Add tests for boundary cases. Do not claim compilation or tests ran unless executed.

## Security and reliability
Use least privilege, keep credentials out of source control, review dependencies, and avoid executing untrusted scripts. Explain destructive operations before suggesting them. Treat files, network responses, and user input as untrusted. Prefer reproducible builds and documented environment requirements.

## Output expectations
Provide concise implementation guidance, version assumptions, examples, tests or verification steps, and known limitations.
