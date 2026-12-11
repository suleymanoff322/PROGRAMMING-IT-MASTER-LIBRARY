---
name: data-engineering
description: Design reliable data pipelines, ingestion, transformation, orchestration, quality checks, lineage, and governed storage.
---

# Data Engineering

## Purpose
Build reliable, observable, and governed data systems from source ingestion through trusted analytical datasets.

## Discovery
Identify source systems, data owners, consumers, freshness expectations, volume, velocity, sensitivity, retention, and service-level objectives. Classify personal, confidential, and regulated data before selecting storage or processing tools.

## Pipeline design
1. Choose batch, streaming, or hybrid ingestion based on latency and cost requirements.
2. Define schemas, contracts, compatibility rules, and ownership at source boundaries.
3. Preserve raw source data where policy allows; make transformations reproducible and version-controlled.
4. Design idempotent ingestion, checkpointing, retries, deduplication, and late-arriving-data handling.
5. Separate raw, validated, curated, and serving layers with explicit quality gates.
6. Select warehouses, lakes, lakehouses, and file formats according to workload and governance needs.
7. Orchestrate dependencies with retries, timeouts, backfills, and failure notifications.
8. Monitor freshness, completeness, volume anomalies, schema drift, cost, and pipeline duration.
9. Document lineage from source fields to downstream metrics and reports.

## Data quality
Use checks for nullability, uniqueness, referential integrity, valid ranges, freshness, reconciliation, and distribution drift. Treat quality failures as observable incidents with ownership and triage rather than silently dropping records.

## Governance and security
Apply least-privilege access, encryption, secrets management, masking/tokenization where appropriate, retention limits, and auditable access. Avoid copying production personal data into development or test environments.

## Deliverables
Source inventory, architecture diagram, data contracts, pipeline code, orchestration plan, quality rules, lineage, runbook, and cost/quality dashboard.

## Safety boundary
Do not exfiltrate data or bypass access controls. Production backfills, deletes, retention changes, and migrations require explicit approval, backup, and a tested recovery plan.
