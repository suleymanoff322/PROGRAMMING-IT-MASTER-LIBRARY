---
name: java
description: Build maintainable Java applications using modern language features, JVM tooling, testing, and secure coding.
---

# Java Development

## Purpose
Build maintainable Java applications using modern language features, JVM tooling, testing, and secure coding.

## Engineering workflow
1. Confirm language/runtime version, platform, project structure, and constraints.
2. Inspect existing conventions and dependencies before changing code.
3. Prefer simple, idiomatic, maintainable designs.
4. Validate external input and handle expected failures explicitly.
5. Add tests for normal behavior, edge cases, and failure paths.
6. Use compiler, formatter, linter, and test tools appropriate to the project.
7. Report assumptions and only claim checks that were actually performed.

## Language-specific practices
Use the project's Java version and build tool (Maven or Gradle). Prefer clear classes, interfaces, records where supported, immutable data where practical, explicit resource management with try-with-resources, and meaningful exception handling. Separate domain logic from I/O. Add JUnit tests for behavior and edge cases. Review concurrency, thread safety, and resource lifecycle. Avoid unsafe deserialization, hardcoded secrets, and string-built SQL; use parameterized queries. Inspect dependencies and never execute unknown build plugins or scripts without review.

## Security and reliability
Use least privilege, keep credentials out of source control, review dependencies, and avoid executing untrusted scripts. Explain destructive operations before suggesting them. Treat files, network responses, and user input as untrusted. Prefer reproducible builds and documented environment requirements.

## Output expectations
Provide concise implementation guidance, version assumptions, examples, tests or verification steps, and known limitations.
