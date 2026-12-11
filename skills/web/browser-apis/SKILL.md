---
name: browser-apis
description: Use modern browser platform APIs safely and progressively.
---

# Browser APIs Engineering

## Discovery
Identify target browsers, secure-context requirements, permission model, privacy implications, data sensitivity, and fallback behavior. Check current compatibility documentation for each API.

## API selection
- Prefer standard platform APIs over unnecessary dependencies when support and behavior meet requirements.
- Feature-detect capabilities rather than relying only on user-agent strings.
- Provide a useful fallback when an API is unavailable, denied, or unsupported.
- Request permissions only after a clear user action and explain why access is needed.
- Treat permission grants as revocable and handle denial or device removal gracefully.

## Common API families
- Fetch: use abort signals, timeouts, status checks, bounded retries, and safe parsing.
- Storage: choose localStorage, sessionStorage, IndexedDB, Cache API, or cookies based on lifetime, size, security, and access semantics.
- Workers: move appropriate CPU-heavy work off the main thread and define cancellation and message validation.
- Geolocation, camera, microphone, notifications, and device APIs: require secure contexts where applicable, explicit permission UX, and data minimization.
- Service workers: version caches carefully, handle offline behavior, and test update/activation flows.
- Clipboard and file APIs: use explicit user gestures and validate imported content.

## Security and privacy
- Treat all network responses, storage values, postMessage payloads, and imported files as untrusted.
- Validate message origins and schemas; never use wildcard target origins for sensitive postMessage data.
- Avoid storing authentication secrets in browser-accessible storage when safer alternatives exist.
- Apply Content Security Policy and safe output handling; avoid eval and unsafe HTML sinks.
- Minimize collection, retention, and transmission of device and location data.

## Reliability
- Handle rejected promises, aborts, quota errors, permission changes, and offline transitions.
- Bound memory, file sizes, concurrency, and retry loops.
- Do not assume background execution or timers run continuously; browsers throttle and suspend pages.
- Test lifecycle behavior across reload, tab close, sleep, and network changes.

## Output expectations
Name the relevant browser support and permission assumptions. Include fallback and failure paths. Do not silently collect sensitive device data or bypass browser permission controls.
