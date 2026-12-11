---
name: mysql-engineering
description: Design, query, operate, and troubleshoot MySQL databases safely and efficiently.
---

# MySQL Engineering

## Purpose
Use this skill to build maintainable MySQL applications, write correct SQL, model relational data, improve query performance, and operate databases safely.

## Workflow
1. Identify the MySQL server version, storage engine, SQL mode, charset/collation, workload, and deployment topology.
2. Clarify correctness requirements: transaction boundaries, consistency, isolation, retention, and recovery objectives.
3. Inspect schema, indexes, constraints, query plans, and representative data volumes before proposing changes.
4. Prefer a reversible migration plan; test against a production-like dataset.
5. Measure before and after with repeatable queries and operational metrics.

## Schema and data modeling
- Use InnoDB for transactional workloads unless a documented requirement dictates otherwise.
- Define primary keys and appropriate foreign keys; select integer, decimal, date/time, and string types based on domain semantics.
- Use DECIMAL for exact monetary values; do not use FLOAT/DOUBLE for exact currency arithmetic.
- Choose utf8mb4 and an intentional collation for modern multilingual text.
- Normalize to avoid update anomalies; denormalize only for measured read-performance needs.
- Add NOT NULL, UNIQUE, CHECK (where supported by the target version), and foreign-key constraints to encode invariants.
- Keep indexes aligned with filtering, joins, ordering, and selectivity. Avoid indexing every column.

## Query engineering
- Use parameterized queries; never interpolate untrusted input into SQL.
- Select only required columns and paginate deterministically using a unique tie-breaker.
- Understand composite-index leftmost-prefix behavior and index condition pushdown.
- Use EXPLAIN, and EXPLAIN ANALYZE where supported, to inspect access paths, estimated versus actual rows, and expensive operations.
- Avoid wrapping indexed columns in functions in predicates unless a suitable functional index exists.
- Use explicit transactions for multi-step invariants and keep transactions short.
- Treat NULL semantics deliberately; use IS NULL rather than equality with NULL.

## Transactions and concurrency
- Understand InnoDB isolation levels, consistent reads, row/gap/next-key locks, deadlocks, and lock wait timeouts.
- Acquire locks in a consistent order; retry deadlock victims with bounded backoff when operations are idempotent.
- Do not hold transactions open while waiting on user input or remote services.
- Use optimistic concurrency (version columns) where appropriate.

## Operations and reliability
- Establish tested backups and point-in-time recovery using binary logs where appropriate.
- Monitor connections, slow queries, replication lag, buffer-pool health, disk capacity, deadlocks, and error rates.
- Plan schema changes for lock duration and table size; use online/in-place DDL only after checking version and operation limitations.
- Validate restore procedures, not merely backup completion.
- Protect credentials with a secret manager and least-privilege database accounts; encrypt connections and restrict network exposure.

## Security
- Use separate application and migration identities.
- Grant only required privileges; avoid application use of root or administrative accounts.
- Keep server and drivers patched; review audit logs and disable unnecessary exposure.
- Treat SQL dumps and logs as sensitive data; redact credentials and personal information.

## Troubleshooting checklist
- Capture the exact query, bind values (redacted), schema, server version, EXPLAIN plan, and relevant metrics.
- Distinguish slow execution from connection-pool saturation, lock contention, disk I/O, and network latency.
- Check cardinality estimates, stale statistics, missing/ineffective indexes, and N+1 application patterns.
- Change one variable at a time and verify with representative load.

## Output expectations
Provide version-aware SQL, explain assumptions, include migration/rollback considerations, and distinguish measured facts from hypotheses. Never run destructive SQL or production migrations without explicit authorization and a verified backup/rollback plan.
