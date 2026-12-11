---
name: kubernetes-operations
description: Kubernetes Operations: practical, safe engineering guidance and defensive best practices.
---

# Kubernetes Operations

Confirm Kubernetes version, cluster context, namespace, and deployment ownership before proposing changes. Use declarative manifests or Helm/Kustomize according to project conventions. Apply least-privilege RBAC, resource requests/limits, probes, secrets management, network policies, and safe rollout strategies. Inspect diffs and use dry-run where supported. Never change production contexts or delete workloads without explicit authorization and rollback planning. Avoid embedding credentials in manifests.
