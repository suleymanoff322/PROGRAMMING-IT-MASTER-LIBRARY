---
name: react-native-engineering
description: Build performant cross-platform mobile apps with React Native and TypeScript.
---

# React Native Engineering

## Project discovery
Confirm React Native version, Expo or bare workflow, architecture, Hermes/runtime assumptions, native modules, target OS versions, and release process. Verify library compatibility before installation.

## Architecture
- Separate screens, navigation, domain logic, data access, and platform adapters.
- Use TypeScript types at application boundaries and runtime validation for untrusted data.
- Keep component state local where possible and use a deliberate shared-state strategy.
- Respect component and navigation lifecycle; cancel subscriptions and requests when no longer needed.
- Isolate platform-specific behavior with clear adapters.

## UI and performance
- Support varied screen sizes, safe areas, keyboard behavior, accessibility labels, font scaling, and reduced motion.
- Use virtualized lists for large datasets and stable keys.
- Avoid expensive work on the JS thread; profile before introducing native complexity.
- Optimize images and avoid unnecessary renders.
- Test on both iOS and Android devices, not only simulators.

## Networking and security
- Use TLS and validate API responses; handle cancellation, timeouts, offline behavior, and retry safety.
- Never embed server-side secrets in the application bundle.
- Store sensitive credentials using platform-backed secure storage.
- Request permissions contextually and handle denial/revocation.
- Review deep links, WebViews, native bridges, and message boundaries as security-sensitive surfaces.

## Testing and delivery
- Test unit logic, components, navigation, native integrations, and end-to-end journeys.
- Validate dependency/native-module compatibility and review package licenses.
- Configure signing, environment separation, crash reporting, and staged releases.
- Redact personal data and tokens from logs and diagnostics.

## Output expectations
State React Native and workflow assumptions, include OS-specific caveats, and test critical flows on both platforms.
