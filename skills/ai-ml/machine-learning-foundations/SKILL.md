---
name: machine-learning-foundations
description: Prepare data, train, evaluate, and deploy classical machine-learning models responsibly.
---

# Machine Learning Foundations

## Problem framing
Define the decision the model supports, target variable, prediction horizon, acceptable error, baseline, and deployment constraints. Determine whether ML is justified versus rules or a simpler statistical method.

## Data preparation
- Inspect provenance, permissions, quality, missingness, duplicates, label reliability, and representativeness.
- Split data before fitting preprocessing steps; use train/validation/test sets or cross-validation appropriate to the data.
- Prevent leakage from future information, target-derived features, duplicate entities, and preprocessing fitted on the full dataset.
- Establish reproducible feature definitions and version datasets.
- Handle imbalance and missing values based on domain context, not convenience alone.

## Modeling
- Start with a simple baseline and compare against more complex models.
- Choose metrics aligned with the real cost of false positives, false negatives, ranking errors, or calibration.
- Tune hyperparameters only using training/validation data; preserve a final untouched test set.
- Use pipelines so preprocessing and model fitting remain consistent.
- Check calibration, subgroup performance, robustness, and uncertainty where relevant.

## Evaluation
- Use time-based or group-aware splits when random splitting would leak information.
- Report confidence intervals or variability where useful.
- Compare against a baseline and document limitations and known failure modes.
- Assess data drift, concept drift, and distribution shifts after deployment.
- Do not infer causality from predictive associations.

## Deployment and governance
- Version code, data, features, model artifacts, and evaluation reports.
- Monitor input quality, prediction distributions, latency, errors, and business outcomes.
- Define rollback, retraining triggers, human review, and model retirement.
- Protect personal data and assess fairness, explainability, and applicable policy requirements.

## Output expectations
State assumptions, dataset split strategy, baseline, metrics, leakage checks, and limitations. Never present a model score without explaining the evaluation design.
