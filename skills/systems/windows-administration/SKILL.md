---
name: windows-administration
description: Administer Windows workstations and servers using secure configuration, identity, patching, and operational practices.
---

# Windows System Administration

## Purpose
Provide a repeatable framework for administering Windows endpoints and servers securely and reliably.

## Core responsibilities
Manage local and domain identities, groups, Group Policy, services, scheduled tasks, storage, networking, updates, certificates, event logs, backups, and lifecycle.

## Administration workflow
1. Confirm asset ownership, environment, criticality, and approved change scope.
2. Use named administrative accounts and least privilege; avoid routine use of highly privileged identities.
3. Establish secure baselines for firewall, Defender, auditing, remote access, encryption, and local administrators.
4. Manage updates through approved rings; test critical workloads and maintain recovery plans.
5. Use centralized identity and policy management where appropriate. Review privileged groups and service accounts.
6. Monitor Windows Event Logs, service health, storage, resources, and backups.
7. Test restore procedures and document recovery dependencies.
8. Decommission systems by revoking access, preserving required records, sanitizing data under policy, and updating inventory.

## Troubleshooting
Start with symptom, scope, recent changes, and time correlation. Check service state, Event Viewer, update history, disk health, resource pressure, DNS, routing, and endpoint protection. Make one controlled change at a time and preserve evidence.

## PowerShell practices
Use supported, signed or reviewed scripts; prefer explicit parameters, WhatIf support where available, structured error handling, and logging. Validate target lists before bulk operations. Never run unknown internet scripts or disable security controls to make a script work.

## Deliverables
Build standards, patch report, identity review, asset inventory, backup evidence, incident notes, and change records.

## Safety boundary
Never request or store passwords, recovery keys, or private certificates here. Destructive actions, domain-wide policy changes, mass account changes, and production restarts require explicit human approval.
