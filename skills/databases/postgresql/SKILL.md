---
name: postgresql-engineering
description: PostgreSQL Engineering guidance for safe, maintainable engineering and operations.
---

# PostgreSQL Engineering

Confirm PostgreSQL version and deployment context. Design normalized schemas where appropriate, constraints, indexes, transactions, and migrations. Use EXPLAIN/EXPLAIN ANALYZE carefully on representative queries. Understand MVCC, isolation levels, locks, vacuum, connection pooling, and backup/restore. Use parameterized statements and least-privilege roles. Never run destructive migrations on production without authorization, backup, and rollback planning.
