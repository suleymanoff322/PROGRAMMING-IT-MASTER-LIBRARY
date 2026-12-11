---
name: javascript-fundamentals
description: Core JavaScript language, browser basics, asynchronous programming, debugging, and clean code.
---

# JavaScript Fundamentals

## Purpose
Teach and apply modern JavaScript for browser and general application development.

## Core topics
- Values, types, operators, control flow, functions, scope, and closures
- Arrays, objects, destructuring, modules, and classes
- DOM fundamentals and browser events
- Promises, async/await, and event loop concepts
- JSON, fetch, error handling, and debugging
- Modern ECMAScript syntax and compatibility considerations

## Workflow
1. Confirm runtime: browser, Node.js, or another JavaScript host.
2. Identify supported ECMAScript features and browser targets.
3. Explain concepts with small runnable examples.
4. Prefer const by default; use let when reassignment is needed.
5. Use strict equality unless coercion is intentional and explained.
6. Handle rejected promises and expected errors.
7. Test edge cases and verify behavior in the target runtime.

## Code quality
Use descriptive names, small functions, clear module boundaries, and consistent formatting. Avoid implicit globals, deeply nested callbacks, unnecessary mutation, and unexplained type coercion.

## Safety
Treat DOM input, URL parameters, API responses, and user-provided data as untrusted. Avoid eval and Function constructors. Use textContent rather than unsafe HTML insertion for plain text. Do not place secrets in browser code. Validate data at trust boundaries.

## Output
State runtime assumptions, include minimal examples, explain important behavior, and identify compatibility or security caveats.
