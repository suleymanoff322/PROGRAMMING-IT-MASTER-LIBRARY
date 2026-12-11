---
name: pytorch-engineering
description: Develop, train, debug, and optimize neural networks with PyTorch.
---

# PyTorch Engineering

## Environment and reproducibility
Record Python, PyTorch, CUDA/ROCm, driver, hardware, and dependency versions. Set seeds where appropriate while documenting that full determinism may reduce performance or remain unavailable for some operations. Save configuration and environment metadata with checkpoints.

## Model development
- Define modules with nn.Module and keep tensor shapes and device placement explicit.
- Separate model, loss, optimizer, scheduler, and data pipeline concerns.
- Use Dataset and DataLoader abstractions with bounded workers and deliberate pin_memory/prefetch settings.
- Verify input/target shapes, dtypes, ranges, and label alignment before long training runs.
- Start with a small-batch overfit test to validate the training loop.

## Training correctness
- Use model.train() for training and model.eval() for evaluation/inference.
- Disable gradient tracking during evaluation using the appropriate context.
- Clear gradients correctly; understand gradient accumulation and optimizer step ordering.
- Handle mixed precision with supported autocast and gradient-scaling patterns for the installed version.
- Monitor loss, task metrics, gradient norms, learning rate, memory, and throughput.
- Check for NaN/Inf values and exploding/vanishing gradients.

## Checkpoints and inference
- Save model state and required optimizer/scheduler/scaler state when resuming training.
- Load checkpoints from trusted sources only; serialized objects can be unsafe.
- Prefer state-dict based workflows and safe loading options supported by the installed version.
- Validate preprocessing and postprocessing parity between training and serving.
- Use batching, inference mode, and measured precision/quantization choices for deployment.

## Performance
- Profile data loading, host-to-device transfer, kernel utilization, and memory before optimizing.
- Use compilation, distributed training, or sharding only when justified by measurements and hardware.
- Avoid retaining computation graphs unintentionally.
- Keep batch sizes and worker counts within memory and stability limits.

## Output expectations
Provide runnable, version-aware examples, tensor shape annotations, reproducibility details, and evaluation guidance. Do not load untrusted checkpoints or claim speedups without benchmarks.
