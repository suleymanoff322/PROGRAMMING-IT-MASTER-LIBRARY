---
name: csharp
description: Build maintainable C# applications and services on the appropriate .NET platform.
---

# C# and .NET Development

## Purpose
Build maintainable C# applications and services on the appropriate .NET platform.

## Engineering workflow
1. Confirm language/runtime version, platform, project structure, and constraints.
2. Inspect existing conventions and dependencies before changing code.
3. Prefer simple, idiomatic, maintainable designs.
4. Validate external input and handle expected failures explicitly.
5. Add tests for normal behavior, edge cases, and failure paths.
6. Use compiler, formatter, linter, and test tools appropriate to the project.
7. Report assumptions and only claim checks that were actually performed.

## Language-specific practices
Inspect target framework and project conventions. Use nullable reference types where practical, async/await for I/O, dependency injection where it clarifies composition, and IDisposable/IAsyncDisposable for resource lifetimes. Handle cancellation and exceptions intentionally. Use parameterized database access and validate external input. Add unit/integration tests. Keep secrets outside source control and check package provenance.

## Security and reliability
Use least privilege, keep credentials out of source control, review dependencies, and avoid executing untrusted scripts. Explain destructive operations before suggesting them. Treat files, network responses, and user input as untrusted. Prefer reproducible builds and documented environment requirements.

## Output expectations
Provide concise implementation guidance, version assumptions, examples, tests or verification steps, and known limitations.
