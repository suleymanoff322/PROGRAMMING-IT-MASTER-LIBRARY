---
name: go
description: Create idiomatic Go services and tools with explicit errors, concurrency safety, and simple package design.
---

# Go Development

## Purpose
Create idiomatic Go services and tools with explicit errors, concurrency safety, and simple package design.

## Engineering workflow
1. Confirm language/runtime version, platform, project structure, and constraints.
2. Inspect existing conventions and dependencies before changing code.
3. Prefer simple, idiomatic, maintainable designs.
4. Validate external input and handle expected failures explicitly.
5. Add tests for normal behavior, edge cases, and failure paths.
6. Use compiler, formatter, linter, and test tools appropriate to the project.
7. Report assumptions and only claim checks that were actually performed.

## Language-specific practices
Confirm Go version and module structure. Prefer small packages, explicit error handling, context propagation, and interfaces at useful boundaries. Use gofmt and go vet; add tests and race detection when appropriate. Bound goroutines and channels, avoid goroutine leaks, and handle cancellation. Validate inputs and avoid logging secrets. Do not claim tests ran unless executed.

## Security and reliability
Use least privilege, keep credentials out of source control, review dependencies, and avoid executing untrusted scripts. Explain destructive operations before suggesting them. Treat files, network responses, and user input as untrusted. Prefer reproducible builds and documented environment requirements.

## Output expectations
Provide concise implementation guidance, version assumptions, examples, tests or verification steps, and known limitations.
