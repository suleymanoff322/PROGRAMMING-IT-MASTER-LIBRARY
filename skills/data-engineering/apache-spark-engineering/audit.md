# Audit: Apache Spark Engineering

- Origin: Original repository-authored skill.
- Scope: Distributed data processing design and operations.
- Safety review: No unauthorized data access or exfiltration guidance.
- Risk notes: Skew, unbounded workloads, and destructive writes can cause cost spikes or data loss.
- Required controls: Representative testing, access control, idempotent writes, checkpoints, and approval for backfills/overwrites.
- External execution: No Spark job is launched.
- Status: Draft; validate API and runtime details against the deployed Spark distribution.
