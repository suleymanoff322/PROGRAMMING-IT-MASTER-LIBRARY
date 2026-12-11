---
name: unreal-engine-development
description: Build Unreal Engine projects using C++, Blueprints, gameplay systems, and profiling.
---

# Unreal Engine Development

## Project discovery
Confirm Unreal Engine version, target platforms, rendering features, C++ toolchain, plugins, networking model, and performance targets. Verify plugin compatibility before upgrades.

## Gameplay architecture
- Use Actors and Components with clear ownership and lifecycle.
- Choose C++ and Blueprints based on complexity, iteration needs, and team workflow.
- Keep gameplay logic modular and avoid uncontrolled dependencies between levels and managers.
- Use reflection and UPROPERTY/UFUNCTION metadata correctly for engine integration.
- Define authoritative ownership for multiplayer state and RPCs.

## Performance
- Profile CPU, GPU, memory, shader compilation, and streaming on target hardware.
- Use LODs, culling, instancing, and asset streaming appropriately.
- Avoid expensive Tick logic when event-driven updates are possible.
- Manage object lifetimes and references to avoid leaks and unexpected retention.
- Validate frame pacing and scalability settings across target devices.

## Multiplayer and security
- Treat clients as untrusted; validate important gameplay decisions on the server.
- Validate RPC ownership, parameters, rate, and state transitions.
- Do not trust client-reported currency, inventory, or competitive outcomes.
- Protect backend credentials and purchase validation flows.
- Test packet loss, latency, reconnects, and authority transitions.

## Output expectations
State engine version, build configuration, networking assumptions, and profiling evidence. Never rely on client-side checks for valuable or competitive state.
