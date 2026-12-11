# Audit: Kafka Stream Processing Engineering

- Origin: Original repository-authored skill.
- Scope: Defensive event-stream architecture and operations.
- Safety review: No unauthorized access or data exfiltration guidance.
- Risk notes: Offset resets, topic deletion, and replay can cause data loss, duplication, or cost spikes.
- Required controls: Least privilege, schema governance, replication, tested recovery, and approval for destructive operations.
- External execution: No Kafka cluster is accessed or changed.
- Status: Draft; validate broker/client configuration against the deployed Kafka version.
