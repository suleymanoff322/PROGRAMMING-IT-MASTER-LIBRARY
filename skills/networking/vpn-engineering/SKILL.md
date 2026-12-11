---
name: vpn-engineering
description: Plan, deploy, troubleshoot, and govern secure remote-access and site-to-site VPN services.
---

# VPN Engineering

## Purpose
Select and operate encrypted connectivity for remote users, branches, and cloud environments.

## Design decisions
- Choose remote-access, site-to-site, or mesh connectivity based on trust boundaries and routing needs.
- Prefer modern, maintained protocols and vendor-supported implementations.
- Select full-tunnel or split-tunnel deliberately; document DNS and egress implications.
- Define identity integration, MFA, device posture, certificate lifecycle, and account disablement.
- Plan address pools, route advertisements, overlapping CIDRs, MTU, DNS, and high availability.
- Keep management planes private and restrict administrative access separately.

## Deployment workflow
1. Confirm business need, data classification, jurisdictions, and approved endpoints.
2. Threat-model stolen devices, compromised accounts, malicious insiders, and untrusted networks.
3. Define cryptographic policy using current vendor guidance; avoid obsolete algorithms.
4. Establish MFA, unique identities, and short-lived credentials where supported.
5. Configure least-privilege routes instead of broad internal network access.
6. Pilot with a small cohort; test reconnect, roaming, DNS, IPv4/IPv6, and failover.
7. Document recovery, revocation, logging, and support procedures.

## Troubleshooting
Verify identity and authorization; client version, time, certificate and MFA; tunnel negotiation and gateway health; routes, DNS, MTU, firewall policy, and overlapping address spaces. Compare with a known-good client and collect only necessary diagnostic metadata.

## Operations
Review active users/devices, revoke lost-device access promptly, patch gateways, rotate certificates/keys under control, and test failover. Apply data minimization and retention policy to logs.

## Deliverables
Architecture diagram, access matrix, configuration baseline, onboarding/offboarding runbook, recovery plan, and access review.

## Safety boundary
Use only authorized VPN endpoints. Do not bypass organizational access policy or monitoring.
