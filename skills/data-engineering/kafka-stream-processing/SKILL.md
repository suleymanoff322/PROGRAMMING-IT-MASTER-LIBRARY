---
name: kafka-stream-processing
description: Design reliable event streaming with Apache Kafka, schema contracts, partitioning, consumer groups, delivery semantics, and operations.
---

# Kafka Stream Processing Engineering

## Purpose
Build reliable event-driven data pipelines with clear delivery, ordering, replay, and operational guarantees.

## Design discovery
Define event producers/consumers, throughput, peak rates, payload size, retention, latency objectives, ordering needs, replay requirements, data sensitivity, and ownership. Decide whether Kafka is justified over simpler messaging or batch transfer.

## Architecture workflow
1. Define topic boundaries around event ownership and lifecycle.
2. Design schemas and compatibility rules; use a governed schema registry where appropriate.
3. Choose partition keys to balance ordering requirements and throughput while avoiding hot partitions.
4. Configure replication, acknowledgements, retention, cleanup policy, and minimum in-sync replicas according to durability needs.
5. Define consumer groups, offset commit strategy, retries, backoff, and dead-letter handling.
6. Design idempotent processing and deduplication where at-least-once delivery can create duplicates.
7. Treat exactly-once semantics as bounded to supported processing and transaction configurations; document external side-effect limitations.
8. Plan replay, backfill, schema migration, and consumer lag remediation.
9. Monitor broker health, under-replicated partitions, request latency, throughput, consumer lag, disk usage, and error rates.

## Security and governance
Use authenticated TLS connections, least-privilege topic ACLs, approved identity lifecycle, encryption at rest where supported, and data classification. Avoid putting secrets or unnecessary personal data in event payloads. Define retention, deletion, and audit requirements.

## Reliability checklist
Validate partition count assumptions, replication, failure tolerance, rebalance behavior, poison-message handling, offset recovery, schema compatibility, and downstream idempotency.

## Deliverables
Event catalog, schema contracts, topic configuration, producer/consumer design, replay plan, dashboard, and incident runbook.

## Safety boundary
Use only authorized clusters and datasets. Topic deletion, retention changes, offset resets, and high-volume replay require explicit approval and recovery planning.
