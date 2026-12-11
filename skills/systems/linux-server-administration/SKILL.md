---
name: linux-server-administration
description: Operate Linux servers with secure access, service management, patching, observability, and resilient backups.
---

# Linux Server Administration

## Purpose
Guide secure day-to-day operation of Linux servers across common distributions.

## Core responsibilities
Manage users/groups, SSH, packages, services, filesystems, storage, networking, logs, scheduled jobs, time sync, firewall policy, backups, and reliability.

## Administration workflow
1. Confirm host ownership, distribution/version, role, criticality, and authorized scope.
2. Use named accounts, approved identity-backed access, MFA/bastion controls where available, and least privilege through sudo.
3. Apply a supported baseline: timely security updates, restricted services, host firewall, auditing, time sync, and controlled SSH.
4. Keep package repositories trusted and verify package provenance. Avoid piping remote scripts into a privileged shell.
5. Manage services using the distribution's supported service manager; document dependencies and restart behavior.
6. Monitor CPU, memory, disk/inodes, filesystem health, network, service status, and system logs.
7. Use tested backups with defined RPO/RTO; perform periodic restore drills.
8. Plan kernel and major-version updates with compatibility testing and recovery options.

## Troubleshooting
Determine whether the issue is host-wide or service-specific. Inspect recent changes, service status, logs, resource pressure, disk/inodes, permissions, DNS, routes, sockets, and firewall rules. Preserve evidence; do not delete files or restart critical services before impact is understood.

## Automation practices
Prefer idempotent configuration management, reviewed version-controlled playbooks, explicit inventory, scoped rollout, and clear rollback. Test on a representative host before broad deployment.

## Deliverables
Host baseline, patch status, access review, service inventory, backup/restore evidence, monitoring dashboard, and incident/change records.

## Safety boundary
Only administer authorized hosts. Never embed secrets in scripts or Git. Destructive filesystem, storage, identity, firewall, and production service changes require explicit approval and verified recovery.
