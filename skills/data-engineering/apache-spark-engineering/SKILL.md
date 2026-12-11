---
name: apache-spark-engineering
description: Build scalable Apache Spark data processing workloads with partitioning, optimization, fault tolerance, and operational monitoring.
---

# Apache Spark Engineering

## Purpose
Design maintainable distributed data processing jobs using Apache Spark while controlling performance, reliability, and cost.

## Workload discovery
Record input size, file count, skew, transformation complexity, latency, concurrency, storage format, cluster limits, and output expectations. Confirm data classification and access policy.

## Engineering workflow
1. Select batch or streaming APIs and a supported Spark/runtime version.
2. Define explicit schemas where possible and validate source compatibility.
3. Use appropriate columnar formats and compression; avoid excessive small files.
4. Partition data based on common filters and data volume, not arbitrary high-cardinality fields.
5. Inspect execution plans and metrics before optimizing.
6. Manage shuffles, joins, caching, broadcast thresholds, and skew using measured evidence.
7. Make writes idempotent and define checkpoint/recovery behavior for streaming.
8. Handle late events, duplicate delivery, schema evolution, and sink semantics explicitly.
9. Test on representative data sizes and monitor executor failures, spill, GC, skew, and throughput.

## Performance principles
Prefer built-in expressions over opaque UDFs where feasible. Select partition counts based on observed workload. Cache only reused data that fits resource limits. Avoid collecting large distributed datasets to the driver. Measure before changing cluster sizing.

## Operational controls
Track job versions, inputs, outputs, run identifiers, data quality, retries, and lineage. Use least-privilege service identities and approved secret stores. Separate development and production data.

## Deliverables
Job design, schema contract, execution plan, data-quality suite, performance baseline, deployment notes, and incident runbook.

## Safety boundary
Run only on authorized datasets and compute environments. Large backfills, overwrites, deletes, and expensive cluster changes require explicit approval and rollback/recovery planning.
