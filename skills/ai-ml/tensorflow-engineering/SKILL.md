---
name: tensorflow-engineering
description: Build and deploy machine-learning models using TensorFlow and Keras.
---

# TensorFlow Engineering

## Environment and data
Record Python, TensorFlow, accelerator, driver, and Keras versions. Verify hardware support and API compatibility. Validate data provenance, licensing, label quality, and train/validation/test separation before training.

## Model development
- Prefer clear Keras models and explicit input/output contracts.
- Define preprocessing as part of a reproducible pipeline and prevent leakage across splits.
- Use tf.data for scalable input pipelines; profile caching, shuffling, batching, and prefetching.
- Validate tensor shapes, dtypes, class mapping, and numerical ranges.
- Establish a simple baseline and a small-data smoke test before full training.

## Training and evaluation
- Select losses and metrics that match the task and class distribution.
- Track validation metrics and use early stopping/checkpointing deliberately.
- Evaluate on an untouched test set and inspect subgroup performance, calibration, and failure cases.
- Monitor NaN/Inf values, overfitting, class imbalance, and distribution shift.
- Keep preprocessing identical between training and serving.

## Deployment
- Save models in supported formats and document required custom objects and signatures.
- Validate model loading and inference in a clean environment.
- Choose serving, export, quantization, or accelerator options based on measured constraints.
- Version datasets, model artifacts, code, and evaluation reports.
- Monitor latency, throughput, input drift, errors, and downstream outcomes.

## Security and governance
- Treat serialized models and datasets as untrusted unless provenance is verified.
- Avoid loading arbitrary custom code from unknown model packages.
- Protect sensitive training data and model endpoints; enforce authorization and rate limits.
- Document limitations, intended use, and human-review requirements.

## Output expectations
State TensorFlow/Keras versions, data split strategy, metrics, and deployment assumptions. Verify exported artifacts with representative tests.
