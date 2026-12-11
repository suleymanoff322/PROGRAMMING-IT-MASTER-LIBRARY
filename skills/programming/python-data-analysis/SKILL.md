---
name: python-data-analysis
description: Analyze datasets with Python, pandas, NumPy, visualization, data quality checks, and reproducible workflows.
---

# Python Data Analysis

## Purpose
Support reproducible data exploration, cleaning, transformation, statistical summaries, and visualization.

## Workflow
1. Identify the question, dataset, units, grain, and expected output.
2. Inspect schema, dimensions, types, missingness, duplicates, and data ranges.
3. Preserve a raw copy and perform transformations in a reproducible pipeline.
4. Validate assumptions and document exclusions.
5. Choose summaries and visualizations that answer the question.
6. Check results against simple independent calculations where possible.
7. Report limitations and avoid overstating causality.

## Practices
- Use pandas for tabular workflows and NumPy for numerical operations where appropriate.
- Parse dates and numeric fields explicitly.
- Distinguish missing values from zeros and meaningful empty strings.
- Check join cardinality before merging datasets.
- Watch for unit mismatches, timezone issues, and duplicate records.
- Use vectorized operations when they improve clarity and performance.
- Set random seeds for reproducible stochastic analysis when relevant.
- Label axes, units, time ranges, and aggregation methods in charts.

## Statistical caution
Distinguish descriptive statistics, correlation, prediction, and causal inference. Check sample size, selection bias, outliers, and uncertainty. Do not invent missing data or imply that a chart proves causation.

## Privacy and safety
Avoid exposing personal or confidential records. Minimize data copied into logs or outputs. Do not upload sensitive datasets to external services without authorization.

## Output
Summarize methods, key findings, data-quality caveats, code, and reproducibility steps.
