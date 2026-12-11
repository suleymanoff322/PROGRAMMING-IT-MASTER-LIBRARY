---
name: mlops-engineering
description: Build reproducible, governed machine-learning delivery pipelines covering data, experiments, models, deployment, monitoring, and rollback.
---

# MLOps Engineering

## Purpose
Make machine-learning systems reproducible, observable, secure, and maintainable from experimentation through production lifecycle.

## Lifecycle discovery
Record business objective, intended users, target population, data sources, prediction requirements, latency, throughput, model risk, privacy constraints, and human oversight expectations.

## Workflow
1. Establish dataset ownership, lineage, access rights, retention, and permitted use.
2. Version code, data references, feature definitions, configuration, and model artifacts.
3. Track experiments with parameters, metrics, environment, random seeds, and artifact identifiers.
4. Build reproducible preprocessing and feature pipelines with validation for leakage, drift, missingness, and schema changes.
5. Evaluate models against baseline and task-specific metrics, subgroup performance, robustness, and operational constraints.
6. Package models with explicit runtime dependencies and model cards or equivalent documentation.
7. Deploy through staged environments with canary or shadow evaluation where appropriate.
8. Monitor service health and model behavior separately: latency/errors and input drift, output drift, quality signals, and feedback loops.
9. Define retraining triggers, human review, approval, rollback, and model retirement.

## Governance and security
Use least-privilege service identities, approved artifact registries, signed or verified artifacts where supported, secret managers, audit trails, and controlled model access. Protect training data and inference logs from unnecessary exposure. Review third-party model licenses and usage restrictions before adoption.

## Evaluation
Test reproducibility, data leakage, model quality, robustness, fairness risks relevant to the use case, performance, rollback, and degradation under missing or shifted inputs. High-impact decisions require human governance and domain review.

## Deliverables
Pipeline architecture, dataset and feature lineage, experiment records, model card, evaluation report, deployment manifest, monitoring plan, and rollback procedure.

## Safety boundary
Do not deploy a model into consequential decision-making without appropriate domain, legal, privacy, and safety review. Do not retrain on personal or restricted data unless its use is authorized.
