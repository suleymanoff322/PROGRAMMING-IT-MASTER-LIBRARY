---
name: python-testing
description: Create maintainable Python unit, integration, and regression tests with pytest and quality tooling.
---

# Python Testing and Quality

## Purpose
Improve Python reliability through focused tests, debugging, code review, and maintainable quality checks.

## Workflow
1. Identify expected behavior and observable interfaces.
2. Reproduce defects with a minimal failing test.
3. Separate unit, integration, and end-to-end concerns.
4. Test normal cases, boundaries, invalid input, and failure behavior.
5. Use fixtures and parametrization to reduce duplication without hiding intent.
6. Run relevant tests and report exactly what was run.
7. Review coverage gaps; do not treat coverage percentage as proof of correctness.

## pytest practices
- Use descriptive test names.
- Keep tests deterministic and isolated.
- Prefer dependency injection or monkeypatching over real external services.
- Mark slow or integration tests clearly.
- Use temporary directories and files for filesystem tests.
- Test API contracts and database behavior at appropriate integration boundaries.
- Avoid tests that depend on execution order or the developer's machine state.

## Debugging
- Capture the full traceback and reproduce the issue.
- Identify the failing assumption.
- Fix the root cause rather than weakening the test.
- Add a regression test.
- Verify nearby behavior after the change.

## Quality tools
Use formatters, linters, type checkers, and security scanners as appropriate to the project. Respect existing configuration and avoid adding tools without a clear benefit.

## Safety
Do not claim tests passed unless they were actually executed. Never remove meaningful tests merely to obtain a green run. Do not put secrets or production customer data in test fixtures or logs.

## Output
List tests added, commands actually executed, results, skipped checks, and known limitations.
