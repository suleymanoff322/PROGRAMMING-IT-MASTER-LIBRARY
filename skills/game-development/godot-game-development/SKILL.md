---
name: godot-game-development
description: Build 2D and 3D games using Godot, scenes, nodes, and GDScript.
---

# Godot Game Development

## Project setup
Confirm Godot major/minor version, renderer, target platforms, input configuration, and export templates. Use version control and keep project settings documented.

## Scene and node architecture
- Compose reusable scenes with clear node responsibilities.
- Use signals for decoupled communication and document signal ownership.
- Keep scripts focused and avoid deeply coupled scene-tree lookups.
- Manage node lifecycles, resources, and references explicitly.
- Separate gameplay rules from UI and presentation.

## Gameplay and performance
- Use physics callbacks and process modes appropriately.
- Prefer event-driven logic over unnecessary per-frame polling.
- Profile scripts, rendering, physics, and memory on target devices.
- Optimize textures, meshes, collision shapes, and resource loading based on evidence.
- Test save/load, pause, scene changes, and input edge cases.

## Quality and delivery
- Use typed GDScript where helpful and keep APIs consistent.
- Test gameplay systems independently and validate export presets.
- Review third-party addons and their licenses before inclusion.
- Protect player data and validate server-side state for online features.

## Output expectations
State Godot version, renderer, target platforms, and export assumptions. Verify behavior on actual target devices.
