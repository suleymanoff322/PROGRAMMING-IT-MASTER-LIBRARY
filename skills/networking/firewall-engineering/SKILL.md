---
name: firewall-engineering
description: Design, configure, validate, and operate host, network, and cloud firewalls using least-privilege policy.
---

# Firewall Engineering

## Purpose
Design and operate firewall policies that limit network access to explicitly required flows while preserving service availability and traceability.

## Operating workflow
1. Establish authorization, system ownership, maintenance window, and rollback path.
2. Inventory interfaces, zones, workloads, exposed services, dependencies, and existing rules.
3. Define policy by source, destination, protocol, port, direction, identity, and business purpose.
4. Apply least privilege: default-deny where appropriate; permit only documented flows.
5. Separate management, user, application, data, and guest traffic where architecture supports it.
6. Stage changes in a test environment or narrow canary scope. Preserve out-of-band management.
7. Validate allowed and denied flows, logging, return traffic, and application health.
8. Review hit counters and logs; remove stale or shadowed rules through change control.

## Platform considerations
- Host firewalls: Windows Defender Firewall and Linux nftables/iptables concepts.
- Network appliances: zones, ACLs, stateful inspection, NAT, high availability, and backups.
- Cloud controls: security groups and network ACLs; distinguish stateful from stateless controls.
- Containers: account for pod/service networking and east-west traffic.

## Rule review checklist
Confirm owner and purpose, narrow source/destination ranges, explicit protocols/ports, direction/statefulness, proportionate logging, expiry for temporary access, and tested rollback.

## Failure handling
Use approved break-glass access, identify the smallest offending change, restore last known-good policy, and preserve logs. Do not broadly disable the firewall as routine troubleshooting.

## Deliverables
Rule matrix, network-flow diagram, change record, test evidence, and periodic recertification report.

## Safety boundary
Only configure explicitly authorized systems. Never expose management interfaces broadly or weaken policy to bypass security review.
