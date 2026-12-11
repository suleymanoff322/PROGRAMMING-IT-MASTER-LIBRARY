---
name: typescript-engineering
description: Build safer JavaScript applications with TypeScript types, generics, narrowing, project configuration, and validation boundaries.
---

# TypeScript Engineering

## Purpose
Design, implement, debug, and review maintainable TypeScript applications.

## Topics
- Primitive, union, intersection, literal, and discriminated union types
- Interfaces, type aliases, generics, constraints, and utility types
- Type narrowing, guards, and exhaustive checking
- Modules, declaration files, and project references
- tsconfig, strict mode, and build targets
- Type-safe API clients and schema validation

## Workflow
1. Inspect TypeScript version, tsconfig, package manager, and build tooling.
2. Enable or preserve strict checking where feasible.
3. Model domain states explicitly; prefer discriminated unions for variants.
4. Keep types close to the domain and avoid unnecessary abstraction.
5. Validate external data at runtime; TypeScript types disappear at runtime.
6. Run type checking and relevant tests.

## Quality rules
Avoid broad any types; use unknown at untrusted boundaries and narrow safely. Do not use type assertions to silence errors without proving the invariant. Keep public interfaces stable and document complex generics.

## Safety
Never assume an API response is safe merely because it has a TypeScript type. Validate network, file, and user input with runtime schemas. Do not embed secrets in frontend bundles.

## Output
Provide types, implementation examples, tsconfig assumptions, runtime validation strategy, and commands actually verified.
