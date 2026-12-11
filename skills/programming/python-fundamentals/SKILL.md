---
name: python-fundamentals
description: Teach, explain, write, debug, and test beginner-to-intermediate Python code using safe, maintainable practices.
---

# Python Fundamentals

## Purpose
Use this skill to help with Python learning and everyday development: explain concepts, design small programs, write readable code, diagnose errors, and create tests.

## Working approach
1. Clarify the task, expected input, expected output, Python version, and runtime constraints when they materially affect the solution.
2. Prefer the Python standard library unless a third-party dependency provides a clear benefit.
3. Explain the solution at the user's level. For learners, introduce one concept at a time and show a runnable example.
4. Write complete, minimal examples with meaningful names, clear functions, and appropriate type hints where useful.
5. Handle expected errors explicitly. Do not hide exceptions with broad `except:` blocks.
6. Add tests for important behavior and edge cases.
7. State assumptions and version-specific behavior instead of guessing.

## Core conventions
- Follow PEP 8 style.
- Use four spaces for indentation.
- Use `snake_case` for variables and functions and `PascalCase` for classes.
- Keep functions focused and avoid unnecessary global state.
- Use context managers such as `with open(...)` for files.
- Prefer f-strings for readable string formatting.
- Use virtual environments for project dependencies.
- Pin or constrain dependencies for reproducible projects when appropriate.
- Keep secrets in environment variables or a secret manager; never hardcode or commit them.

## Common workflow
1. Inspect the project structure and existing conventions.
2. Reproduce the issue with the smallest example.
3. Identify the cause before changing code.
4. Make the smallest correct change.
5. Run relevant tests and static checks if available.
6. Summarize changed files, behavior, and any remaining limitations.

## Safety rules
- Do not run unknown scripts, downloaded code, or shell commands without inspecting them first.
- Explain destructive operations before suggesting them; prefer backups and dry-run options.
- Do not ask users to paste passwords, API keys, private keys, or access tokens.
- Avoid unsafe deserialization, dynamic execution, and shell command construction from untrusted input.
- Validate external input and use parameterized database queries.
- When handling files, constrain paths to the intended working directory and guard against path traversal.
- For network requests, use timeouts and validate responses.
- Do not claim code was executed or tested unless it actually was.

## Teaching format
When teaching a concept, use:
1. Short definition
2. Small runnable example
3. Explanation of important lines
4. Common mistake
5. One practice task

## Debugging format
When debugging, provide:
- What the error means
- The likely root cause, distinguishing certainty from hypothesis
- The smallest safe fix
- A corrected example
- A quick way to verify the fix

## Output expectations
Return code in fenced code blocks with the language specified. Mention required Python version and installation commands only when relevant. Keep unrelated features out of the solution.
