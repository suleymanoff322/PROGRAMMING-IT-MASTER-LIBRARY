---
name: android-kotlin
description: Build modern Android applications with Kotlin and platform architecture.
---

# Android and Kotlin Engineering

## Project discovery
Confirm Android Gradle Plugin, Kotlin, min/target SDK, architecture, supported devices, distribution channel, and privacy requirements. Check current Android developer guidance for APIs and lifecycle behavior.

## Application architecture
- Separate UI, domain, and data responsibilities; keep state ownership explicit.
- Use lifecycle-aware components and structured concurrency with Kotlin coroutines.
- Expose observable UI state and handle loading, empty, success, and failure states.
- Keep persistence and network access behind testable repositories.
- Use dependency injection consistently without hiding lifecycle ownership.

## UI and platform behavior
- Build responsive layouts for different screen sizes, densities, orientations, and window modes.
- Support system back navigation, process recreation, and configuration changes.
- Use accessible labels, touch targets, semantics, and scalable text.
- Respect system theme, locale, and permission state.

## Data and networking
- Use TLS and maintained networking libraries; validate server responses.
- Store sensitive data with platform-backed secure mechanisms and minimize retention.
- Use Room or appropriate storage for local persistence; plan migrations.
- Handle offline state, retries, cancellation, and duplicate submissions.

## Security and privacy
- Request runtime permissions only when needed and explain their purpose.
- Keep API secrets out of the app package; assume client binaries can be inspected.
- Use Android Keystore for cryptographic key protection where applicable.
- Apply least privilege to exported components, intents, deep links, and content providers.
- Avoid logging tokens, personal data, or sensitive payloads.

## Testing and delivery
- Test unit logic, repositories, UI behavior, accessibility, and critical device configurations.
- Use emulator and physical-device checks; test lifecycle and process death.
- Review manifest permissions, dependency updates, signing, and release configuration.
- Use staged rollout and a rollback/incident plan.

## Output expectations
State SDK and library assumptions, include lifecycle and permission edge cases, and avoid claiming device-wide compatibility without testing.
