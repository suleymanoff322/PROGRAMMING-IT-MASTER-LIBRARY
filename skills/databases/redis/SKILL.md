---
name: redis-engineering
description: Design and operate Redis data structures, caching, messaging, and reliability patterns.
---

# Redis Engineering

## Purpose
Use this skill to select Redis data structures and deployment patterns, implement reliable caching and messaging, and diagnose performance or availability issues.

## First establish the role
Identify whether Redis is used as a cache, primary ephemeral store, session store, rate limiter, queue, stream processor, or coordination service. Confirm Redis version, topology, persistence settings, memory limit, eviction policy, and client behavior. Do not assume cache semantics when Redis holds authoritative state.

## Data modeling
- Choose structures by access pattern: Strings for simple values/counters, Hashes for records, Sets for uniqueness, Sorted Sets for ranking/time ordering, Lists for simple queues, and Streams for append-oriented event processing.
- Define key naming conventions, ownership, TTL policy, maximum value sizes, and expected cardinality.
- Use namespaced keys and avoid unbounded key growth.
- Prefer atomic commands or Lua scripts for multi-step invariants; keep scripts bounded and predictable.
- Use SCAN-family iteration for operational scans; avoid KEYS on production-sized keyspaces.

## Caching patterns
- Use cache-aside with explicit expiration and a clear invalidation strategy.
- Protect against cache stampedes with request coalescing, jittered TTLs, or bounded locks.
- Consider negative caching for repeated misses, with short and deliberate TTLs.
- Do not cache secrets or sensitive data without a documented protection and retention design.
- Define behavior when Redis is unavailable: controlled fallback, fail-closed, or degraded mode according to the business invariant.

## Reliability and persistence
- Understand RDB snapshots, AOF, fsync policies, replication, Sentinel, and Cluster trade-offs for the actual workload.
- Replication is not equivalent to a backup; maintain independent, tested backups when data matters.
- Test failover, restore, and resharding procedures.
- Set maxmemory and an eviction policy deliberately; monitor memory fragmentation, keyspace growth, evictions, rejected writes, replication lag, and persistence failures.
- Account for replication and cluster behavior when designing consistency-sensitive operations.

## Concurrency and messaging
- Use atomic counters and conditional commands for simple coordination.
- Distributed locks require unique ownership tokens, bounded leases, safe release, and careful failure analysis; do not treat a lock as a universal correctness mechanism.
- For Streams or queues, define acknowledgement, pending-entry recovery, retry limits, idempotency, and dead-letter handling.
- Pub/Sub is ephemeral and does not provide durable delivery; use Streams or an external broker when persistence and replay are required.
- Rate limiting can use token-bucket or sliding-window designs; state the precision and burst behavior.

## Performance
- Measure command latency, slow log, command frequency, hot keys, big keys, network round trips, and client connection usage.
- Avoid large blocking operations and expensive commands on latency-sensitive paths.
- Pipeline independent commands to reduce round trips, while bounding pipeline size.
- Keep values and Lua work bounded; inspect memory with appropriate sampling tools.

## Security and operations
- Require authentication, use ACL users with least privilege, restrict network access, and use TLS where supported and required.
- Protect backups and persistence files; rotate credentials and patch Redis.
- Do not expose Redis directly to untrusted networks.
- Separate development, staging, and production; require approval for FLUSH*, CONFIG changes, failover, and data deletion.

## Output expectations
State assumptions about durability and consistency, include failure-mode behavior, and provide commands appropriate to the deployed version. Never run destructive commands or change production configuration without explicit authorization.
