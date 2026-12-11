---
name: design-patterns-engineering
description: Select and apply software design patterns pragmatically while preserving clarity, cohesion, testability, and maintainability.
---

# Software Design Patterns Engineering

## Purpose
Use design patterns as communication tools and proven structures, not mandatory templates or substitutes for understanding the problem.

## Selection workflow
1. Describe the concrete design problem and constraints.
2. Identify forces involved: change frequency, coupling, object creation, state, concurrency, integration, and testability.
3. Consider the simplest implementation first.
4. Select a pattern only when it reduces complexity or clarifies a recurring decision.
5. Define participants, responsibilities, interfaces, lifecycle, and failure behavior.
6. Add tests that verify behavior rather than internal implementation details.
7. Review whether the abstraction remains proportionate as requirements evolve.

## Pattern families
- Creational: Factory Method, Abstract Factory, Builder, Prototype, Singleton (use with caution).
- Structural: Adapter, Facade, Decorator, Composite, Proxy, Bridge.
- Behavioral: Strategy, Observer, Command, State, Template Method, Iterator, Chain of Responsibility.
- Architectural: Dependency Injection, Repository, Unit of Work, CQRS, Event-driven patterns; use only when their trade-offs fit.

## Practical guidance
Prefer composition over inheritance when behavior varies independently. Use Strategy for interchangeable algorithms; avoid it when a simple conditional is clearer. Use Adapter to isolate external interfaces and Facade to simplify complex subsystems. Use Decorator for composable cross-cutting behavior with clear ordering. For events, define delivery guarantees, ordering, retries, and duplicate handling. Treat Singleton as a shared-state risk; prefer explicit lifecycle and dependency injection.

## Review checklist
Check naming, ownership, lifecycle, error handling, concurrency, test seams, dependency direction, and whether the pattern removes more complexity than it introduces.

## Deliverables
Pattern rationale, small design diagram, interface contract, example implementation, tests, and rejected alternatives.

## Safety boundary
Do not introduce reflection, dynamic code loading, or global mutable state without a clear need and security review.
