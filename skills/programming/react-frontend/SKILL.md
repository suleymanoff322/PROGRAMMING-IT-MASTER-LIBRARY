---
name: react-frontend
description: Create accessible, maintainable React interfaces with components, hooks, state, forms, testing, and performance practices.
---

# React Frontend Development

## Purpose
Design, implement, debug, and test modern React user interfaces.

## Workflow
1. Inspect React version, build tool, routing, styling, and project conventions.
2. Identify component boundaries and data flow.
3. Keep components focused and use hooks according to React rules.
4. Model loading, success, empty, and error states explicitly.
5. Validate forms and handle asynchronous requests safely.
6. Add accessible interactions and responsive layouts.
7. Test user-visible behavior and important edge cases.

## Practices
- Prefer function components and built-in hooks.
- Keep state as local as possible; lift it only when shared.
- Avoid effects for values that can be derived during render.
- Use stable keys for mapped elements.
- Memoize only when measurement or identity requirements justify it.
- Separate reusable UI from domain-specific behavior.
- Provide semantic HTML, keyboard access, labels, and focus behavior.

## Safety
Do not render untrusted HTML. Avoid storing sensitive tokens in localStorage unless the threat model explicitly justifies it. Validate server data and enforce authorization on the server, never only in the UI.

## Output
Provide component structure, state/data flow, accessibility notes, tests, and version assumptions.
