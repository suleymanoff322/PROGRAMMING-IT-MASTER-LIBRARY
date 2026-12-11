---
name: python-advanced
description: Advanced Python language features, architecture, performance, concurrency, and maintainability.
---

# Python Advanced

## Purpose
Guide intermediate and advanced Python development with emphasis on language semantics, maintainable architecture, performance, and reliable concurrency.

## Topics
- Iterators, generators, comprehensions, and lazy evaluation
- Decorators, closures, descriptors, and context managers
- Dataclasses, enums, protocols, abstract base classes, and typing
- Exceptions, resource management, and logging
- Modules, packages, imports, and project layout
- Asyncio, threading, multiprocessing, and concurrent.futures
- Profiling, benchmarking, memory use, and optimization
- Packaging, dependency constraints, and reproducible environments

## Workflow
1. Confirm Python version and runtime constraints.
2. Inspect existing architecture and public interfaces.
3. Prefer simple, explicit designs over clever abstractions.
4. Explain trade-offs before introducing concurrency or complex patterns.
5. Measure performance before optimizing.
6. Add tests for behavior, failure cases, and concurrency boundaries.

## Engineering rules
- Use type hints where they improve clarity; do not pretend annotations enforce runtime validation.
- Keep I/O boundaries explicit.
- Use context managers for resources.
- Avoid mutable default arguments and hidden shared state.
- Avoid premature micro-optimization.
- Design cancellation, timeout, and exception behavior for concurrent tasks.
- Do not block the event loop with long synchronous work.
- Document thread-safety and process-safety assumptions.

## Safety
Never execute unknown code to inspect it. Avoid dynamic evaluation of untrusted input. Treat pickle and similar object deserialization formats as unsafe for untrusted data. Do not expose secrets in logs or exception messages.

## Output
State supported Python versions, design assumptions, complexity/performance trade-offs, and verification steps.
