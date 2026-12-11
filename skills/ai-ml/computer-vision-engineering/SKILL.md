---
name: computer-vision-engineering
description: Design computer-vision systems for image and video tasks with dataset governance, evaluation, deployment, and privacy safeguards.
---

# Computer Vision Engineering

## Purpose
Guide development of image and video systems such as classification, detection, segmentation, tracking, OCR, and visual inspection.

## Requirements
Define the visual task, camera/sensor properties, scene variability, operating distance, resolution, frame rate, latency, environment, error costs, and human review needs. Clarify whether images contain identifiable people or sensitive spaces.

## Dataset workflow
1. Confirm rights, consent or other lawful basis, provenance, and permitted use for each dataset.
2. Define labels, annotation guidance, quality review, and disagreement resolution.
3. Split by subject, location, time, or source as needed to prevent leakage.
4. Inspect class balance, rare conditions, lighting, occlusion, weather, camera shift, and subgroup coverage.
5. Apply augmentation only when it preserves the real task semantics.
6. Document dataset versions, transformations, and known limitations.

## Model workflow
Select a baseline appropriate to the task and deployment constraints. Evaluate task metrics such as precision, recall, mAP, IoU, tracking quality, OCR error rate, and calibration where relevant. Inspect false positives and false negatives under representative conditions. Test robustness to blur, lighting shifts, compression, occlusion, and sensor changes.

## Deployment and monitoring
Optimize latency and memory without silently degrading quality. Validate model/runtime compatibility, batch behavior, hardware acceleration, and failure handling. Monitor input shifts, confidence distributions, task quality, and camera health. Provide fallbacks and human review for uncertain or consequential outcomes.

## Privacy and safety
Minimize image retention, restrict access, redact where appropriate, and avoid collecting more than the use case needs. Do not infer sensitive traits or make high-impact identity decisions without appropriate authorization and safeguards.

## Deliverables
Requirements, data and label specification, model evaluation, robustness report, deployment profile, privacy assessment, and monitoring plan.

## Safety boundary
Do not use vision systems for covert surveillance, sensitive-trait inference, or consequential identification without lawful authority and appropriate safeguards.
