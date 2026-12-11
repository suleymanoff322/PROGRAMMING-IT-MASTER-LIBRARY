---
name: incident-response
description: Coordinate defensive triage, containment, recovery, and lessons learned.
---

# Cybersecurity Incident Response

## Preparation
Maintain an incident plan, severity definitions, contact tree, asset inventory, logging coverage, backup strategy, legal/privacy escalation paths, and decision authority. Exercise the plan periodically.

## Triage
- Establish what is known, when it was detected, affected assets, identities, and business impact.
- Preserve relevant logs and evidence with timestamps, access controls, and chain-of-custody notes.
- Distinguish confirmed facts from hypotheses.
- Identify whether the event is ongoing and whether safety, privacy, or regulatory escalation is required.

## Containment
- Select proportionate containment actions with system owners.
- Preserve evidence before disruptive actions when feasible.
- Revoke compromised credentials, isolate affected assets, or restrict access according to the incident plan.
- Avoid destructive cleanup that removes evidence or worsens availability.
- Document every action, approval, timestamp, and observed result.

## Eradication and recovery
- Identify root cause and persistence mechanisms using authorized forensic methods.
- Patch or remediate the exploited weakness and rotate affected secrets.
- Restore from known-good backups and validate integrity.
- Increase monitoring and verify that attacker access has been removed.
- Return services gradually with clear rollback conditions.

## Communications and learning
- Coordinate internal, customer, regulator, law-enforcement, and vendor communications through authorized owners.
- Share accurate, approved facts; do not speculate publicly.
- Conduct a blameless post-incident review with timeline, root causes, contributing factors, and prioritized actions.
- Track remediation owners and due dates.

## Output expectations
Provide a structured incident timeline, confirmed impact, containment decisions, evidence gaps, recovery criteria, and follow-up actions. Do not destroy evidence or make unsupported attribution claims.
