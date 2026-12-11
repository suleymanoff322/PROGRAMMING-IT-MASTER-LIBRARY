---
name: cpp
description: Develop modern C++ with RAII, value semantics, standard library facilities, and robust testing.
---

# C++ Development

## Purpose
Develop modern C++ with RAII, value semantics, standard library facilities, and robust testing.

## Engineering workflow
1. Confirm language/runtime version, platform, project structure, and constraints.
2. Inspect existing conventions and dependencies before changing code.
3. Prefer simple, idiomatic, maintainable designs.
4. Validate external input and handle expected failures explicitly.
5. Add tests for normal behavior, edge cases, and failure paths.
6. Use compiler, formatter, linter, and test tools appropriate to the project.
7. Report assumptions and only claim checks that were actually performed.

## Language-specific practices
Confirm compiler, C++ standard, and platform. Prefer RAII, smart pointers, value semantics, standard containers/algorithms, and const-correct interfaces. Avoid raw owning pointers and manual resource management where possible. Consider exception safety, lifetime, move semantics, and concurrency. Use compiler warnings, sanitizers, and tests. Do not assume a compiler or standard version without checking.

## Security and reliability
Use least privilege, keep credentials out of source control, review dependencies, and avoid executing untrusted scripts. Explain destructive operations before suggesting them. Treat files, network responses, and user input as untrusted. Prefer reproducible builds and documented environment requirements.

## Output expectations
Provide concise implementation guidance, version assumptions, examples, tests or verification steps, and known limitations.
