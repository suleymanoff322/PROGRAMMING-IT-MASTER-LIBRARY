---
name: roblox-luau-development
description: Create Roblox experiences with Luau, client-server architecture, and secure gameplay systems.
---

# Roblox Studio and Luau Development

## Project discovery
Confirm Roblox Studio environment, experience structure, target devices, monetization features, networking model, and team workflow. Use version control and document remotes and shared modules.

## Client-server architecture
- Treat the server as authoritative for currency, inventory, progression, purchases, and competitive outcomes.
- Treat all client remote-event/function arguments as untrusted.
- Validate types, ranges, ownership, rate, and current game state on the server.
- Apply per-player rate limits and reject impossible or repeated actions.
- Keep server-only logic and secrets in server containers; never rely on LocalScripts for security.

## Luau and gameplay design
- Use ModuleScripts for reusable logic and clear module boundaries.
- Keep client UI/input separate from server state and game rules.
- Manage connections, tasks, and object lifetimes to prevent leaks.
- Use data stores with retry-safe, bounded operations and safe schema evolution.
- Design saving for throttling, transient failures, and server shutdown.

## Security and moderation
- Validate all purchases and entitlements through trusted platform services.
- Do not trust client-reported prices, rewards, positions, or cooldown completion.
- Protect user-generated content and comply with platform safety and moderation rules.
- Avoid collecting unnecessary personal data.

## Performance and testing
- Profile server and client separately.
- Test network latency, exploit-like malformed inputs, reconnects, data-store failure, and mobile performance.
- Bound loops, remote traffic, memory, and physics workload.
- Test updates in a private test experience before publishing.

## Output expectations
State server/client boundaries and include negative tests for remote validation. Never provide exploit or cheat scripts targeting other experiences.
