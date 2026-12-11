---
name: javascript-advanced
description: Advanced JavaScript runtime behavior, asynchronous patterns, modules, performance, and architecture.
---

# JavaScript Advanced

## Purpose
Support advanced JavaScript engineering across language semantics, asynchronous systems, architecture, and performance.

## Topics
- Execution contexts, lexical environments, closures, and prototypes
- Event loop, microtasks, tasks, and scheduling
- Promises, async iterators, streams, and cancellation patterns
- Modules, bundling, package boundaries, and interoperability
- Memory management, profiling, and performance measurement
- Functional patterns, immutability, and state management
- Web workers and concurrency boundaries

## Workflow
1. Confirm runtime and target environments.
2. Reproduce behavior with a minimal example.
3. Explain relevant language/runtime semantics.
4. Prefer explicit control flow and maintainable abstractions.
5. Profile before optimizing.
6. Test rejection, cancellation, race, and boundary conditions.

## Engineering rules
Avoid unhandled promise rejections, accidental shared mutable state, unbounded concurrency, and blocking the main thread. Use AbortController or equivalent cancellation where appropriate. Document ordering and race assumptions.

## Safety
Do not execute untrusted dynamic code. Avoid eval, unsafe deserialization, and untrusted HTML injection. Do not expose credentials in client bundles or logs.

## Output
Describe runtime assumptions, trade-offs, failure modes, and concrete verification steps.
