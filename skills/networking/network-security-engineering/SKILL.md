---
name: network-security-engineering
description: Build defense-in-depth network controls, segmentation, monitoring, and secure network operations.
---

# Network Security Engineering

## Purpose
Translate security requirements into practical network architecture and operational controls.

## Assessment workflow
1. Establish authorized scope, asset owners, critical services, and data flows.
2. Inventory network assets, trust boundaries, exposed services, and management planes.
3. Model threats including unauthorized access, lateral movement, misconfiguration, denial of service, and supply-chain compromise.
4. Prioritize controls by criticality, exposure, likelihood, and business impact.

## Architecture controls
- Segment networks by trust, workload, sensitivity, and operational need.
- Restrict east-west traffic as well as internet ingress/egress.
- Protect administrative interfaces with separate management paths, MFA, and audited access.
- Use secure DNS, encrypted transport, and authenticated management protocols.
- Apply secure configuration baselines and timely patch management.
- Use network access control and device posture where supported.
- Design resilience and define provider-supported DDoS response.

## Monitoring and response
Collect proportionate flow, DNS, firewall, authentication, and infrastructure telemetry. Centralize relevant logs, synchronize time, restrict log access, and define retention. Establish alert ownership and escalation. Correlate events and validate business context rather than treating one indicator as proof of compromise.

## Review metrics
Track asset coverage, segmentation exceptions, stale rules, exposed management services, patch latency, logging coverage, and remediation age.

## Deliverables
Network security architecture, data-flow map, control matrix, exception register, monitoring plan, and incident runbooks.

## Safety boundary
This skill is for defensive network security on owned or explicitly authorized environments. Validation must stay within approved scope and rules of engagement.
