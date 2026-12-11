---
name: swift-ios-engineering
description: Build secure, maintainable iOS applications using Swift and Apple platform frameworks.
---

# Swift and iOS Engineering

## Project discovery
Confirm Swift and Xcode versions, minimum iOS version, target devices, app architecture, distribution method, and data/privacy obligations. Verify API availability against deployment targets.

## Architecture and concurrency
- Separate presentation, domain logic, and data access with clear ownership.
- Use Swift concurrency appropriately; isolate shared mutable state and respect actor boundaries.
- Model UI state explicitly and handle cancellation and task lifetime.
- Avoid blocking the main actor with expensive work.
- Keep dependencies and platform adapters testable.

## UI and accessibility
- Support Dynamic Type, VoiceOver, sufficient contrast, Reduce Motion, and accessible controls.
- Respect safe areas, device sizes, orientation, and system appearance.
- Provide clear permission rationale and graceful denial paths.
- Follow platform navigation and interaction conventions.

## Data and networking
- Use URLSession or maintained libraries with TLS and explicit timeout behavior.
- Validate remote data and handle offline, cancellation, and server failures.
- Use Keychain for appropriate secrets and protect sensitive local data.
- Define persistence migrations, backup behavior, and data deletion.

## Security and privacy
- Request only necessary permissions and explain data use.
- Do not embed long-lived server secrets in the app.
- Apply least privilege to entitlements, URL schemes, and app groups.
- Avoid logging tokens, personal information, and private content.
- Review privacy manifests, tracking declarations, and SDK data collection requirements.

## Testing and release
- Test business logic, async behavior, persistence, UI, accessibility, and critical OS versions.
- Use simulators and real devices for permission, notification, camera, and lifecycle behavior.
- Review signing, entitlements, dependency licenses, and release configuration.
- Use staged release and monitor crashes and performance.

## Output expectations
State Xcode/Swift/iOS assumptions and verify platform availability. Never claim App Store compliance without reviewing current requirements.
