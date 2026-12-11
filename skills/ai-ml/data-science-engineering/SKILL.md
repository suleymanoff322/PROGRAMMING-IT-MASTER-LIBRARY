---
name: data-science-engineering
description: Plan rigorous data analysis and experiments with sound statistics, reproducibility, validation, and transparent communication.
---

# Data Science Engineering

## Purpose
Produce reliable analytical results by translating questions into measurable hypotheses, appropriate data methods, and transparent conclusions.

## Problem framing
Clarify the decision the analysis should support, target population, unit of analysis, time horizon, outcome definition, constraints, and acceptable uncertainty. Separate descriptive, diagnostic, predictive, and causal questions.

## Analysis workflow
1. Identify data owners, provenance, collection method, definitions, missingness, and permitted use.
2. Create a data dictionary and inspect quality, coverage, duplicates, outliers, and temporal consistency.
3. Define hypotheses and analysis plans before inspecting outcomes when confirmation bias is a concern.
4. Choose methods appropriate to sampling design, distribution, dependence, and measurement scale.
5. Split training/validation/test data without leakage; respect time and group boundaries where relevant.
6. Quantify uncertainty with confidence or credible intervals and report effect sizes, not only p-values.
7. Check assumptions, multiple comparisons, confounding, selection bias, survivorship bias, and sensitivity to modeling choices.
8. Validate findings on holdout data or independent sources where possible.
9. Document reproducible code, environment, transformations, limitations, and known gaps.

## Experiment design
Specify control/treatment, randomization unit, exposure, primary metric, guardrail metrics, sample-size rationale, stopping rules, and analysis window. Avoid repeatedly checking results and changing the stopping rule without a valid sequential design.

## Communication
Distinguish observation from inference and causal claims. Present denominators, uncertainty, practical significance, caveats, and data limitations. Avoid charts that hide distribution or distort scale.

## Deliverables
Question brief, data dictionary, analysis notebook or scripts, experiment plan, validation results, reproducibility notes, and decision-focused report.

## Safety boundary
Use only data authorized for the stated purpose. Minimize personal data and avoid claims that exceed the study design or evidence.
