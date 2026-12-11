---
name: unity-game-development
description: Build games in Unity with C#, scenes, physics, UI, and performance practices.
---

# Unity Game Development

## Project setup
Confirm Unity editor version, render pipeline, target platforms, input system, package versions, and performance budget. Use version control and a documented project structure.

## Architecture
- Separate gameplay systems, presentation, data, and platform services.
- Use prefabs and ScriptableObjects for reusable content and configuration where appropriate.
- Keep MonoBehaviour responsibilities focused; avoid oversized manager classes and hidden global state.
- Use events or explicit interfaces for decoupled communication.
- Manage object lifecycles and subscriptions to prevent leaks and stale references.

## Gameplay and physics
- Understand Update, FixedUpdate, and LateUpdate responsibilities.
- Use physics APIs consistently with the selected update model.
- Avoid expensive per-frame allocations and repeated scene-wide searches.
- Pool frequently created/destroyed objects when profiling demonstrates benefit.
- Make input, pause, save/load, and scene transitions deterministic and testable.

## Performance and delivery
- Profile CPU, GPU, memory, garbage collection, and loading on target hardware.
- Optimize assets, draw calls, shaders, lighting, and addressable content based on evidence.
- Test different aspect ratios, input devices, frame rates, and platform constraints.
- Protect player data and validate purchases/server-authoritative state in online games.

## Output expectations
State Unity and package versions, target platform, architecture assumptions, and test plan. Do not claim performance gains without profiling.
