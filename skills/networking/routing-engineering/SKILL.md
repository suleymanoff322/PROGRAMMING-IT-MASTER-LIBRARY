---
name: routing-engineering
description: Design, troubleshoot, and document IP routing across enterprise, data-center, and cloud networks.
---

# Routing Engineering

## Purpose
Support reliable IP routing with controlled reachability and predictable failover.

## Core concepts
Understand IPv4/IPv6 addressing, subnetting, longest-prefix match, static/default routes, administrative distance or preference, metrics, aggregation, and asymmetric routing. Distinguish routing control plane from packet-forwarding data plane.

## Design workflow
1. Define sites, VLANs, address plans, VRFs/tenants, transit links, and routing ownership.
2. Document expected prefixes and allowed route propagation.
3. Select static routing for small stable topologies or a dynamic protocol suitable for scale and operational maturity.
4. For dynamic routing, specify neighbors, authentication where supported, filtering, summarization, timers, and route-policy boundaries.
5. Prevent accidental default-route propagation, route leaks, and unintended transit.
6. Plan convergence, redundancy, maintenance, and rollback.
7. Validate reachability, path selection, failover, and return paths from multiple segments.

## Troubleshooting
Confirm link state, VLAN/tagging, addressing, and next-hop reachability. Inspect routing and forwarding tables; verify the most-specific route. Check adjacency health and route filters. Trace paths in both directions. Check MTU, ACL/firewall policy, NAT, and DNS when symptoms are application-specific. Preserve before/after outputs.

## Documentation
Maintain topology diagrams, IPAM records, routing policy, peer inventory, failover behavior, and tested rollback steps. Record owners and review dates.

## Safety boundary
Only change authorized networks. Avoid broad route redistribution or default-route changes without peer review and verified recovery.
