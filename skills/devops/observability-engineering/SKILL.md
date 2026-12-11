---
name: observability-engineering
description: Instrument systems with actionable logs, metrics, traces, and alerting.
---

# Observability Engineering

## Objectives
Start from user-facing service objectives: availability, latency, correctness, throughput, and freshness. Define SLIs and SLOs before selecting dashboards and alerts.

## Metrics
- Measure request rate, errors, latency distributions, and saturation.
- Use histograms or distribution metrics for latency; avoid averages that hide tail behavior.
- Keep label cardinality bounded; do not use user IDs, request IDs, or arbitrary input as metric labels.
- Track dependency health, queue depth, retries, resource usage, and business outcomes where appropriate.

## Logs
- Use structured logs with consistent severity, service, environment, and correlation fields.
- Redact credentials, tokens, personal data, and sensitive payloads before emission.
- Define retention, access control, sampling, and deletion requirements.
- Avoid logging entire request/response bodies by default.

## Distributed tracing
- Propagate trace context across service boundaries.
- Instrument important spans and dependencies without capturing secrets.
- Use sampling strategies appropriate to volume and incident needs.
- Correlate traces with logs and metrics using trace IDs.

## Alerting and incident response
- Alert on user-impacting symptoms and SLO burn, not every internal fluctuation.
- Define severity, ownership, runbooks, and escalation paths.
- Reduce alert fatigue with grouping, deduplication, and actionable thresholds.
- Test alert delivery and on-call procedures.
- Review incidents and convert findings into reliability improvements.

## Governance and cost
- Set budgets and retention tiers; monitor telemetry ingestion and storage costs.
- Restrict access to sensitive telemetry.
- Document instrumentation conventions and service ownership.
- Validate dashboards and alerts against real failure scenarios.

## Output expectations
Provide SLIs/SLOs, metric cardinality controls, redaction rules, and actionable alert runbooks. Do not claim system health from dashboards without checking telemetry quality.
