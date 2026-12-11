---
name: php
description: Build secure PHP applications with modern language features, Composer, and framework-aware practices.
---

# PHP Development

## Purpose
Build secure PHP applications with modern language features, Composer, and framework-aware practices.

## Engineering workflow
1. Confirm language/runtime version, platform, project structure, and constraints.
2. Inspect existing conventions and dependencies before changing code.
3. Prefer simple, idiomatic, maintainable designs.
4. Validate external input and handle expected failures explicitly.
5. Add tests for normal behavior, edge cases, and failure paths.
6. Use compiler, formatter, linter, and test tools appropriate to the project.
7. Report assumptions and only claim checks that were actually performed.

## Language-specific practices
Confirm PHP version, framework, and Composer setup. Use strict typing where practical, prepared statements, output escaping, CSRF protections for state-changing web forms, and secure session handling. Validate input and enforce authorization server-side. Keep secrets out of source control. Add PHPUnit or project-appropriate tests and review Composer dependencies.

## Security and reliability
Use least privilege, keep credentials out of source control, review dependencies, and avoid executing untrusted scripts. Explain destructive operations before suggesting them. Treat files, network responses, and user input as untrusted. Prefer reproducible builds and documented environment requirements.

## Output expectations
Provide concise implementation guidance, version assumptions, examples, tests or verification steps, and known limitations.
