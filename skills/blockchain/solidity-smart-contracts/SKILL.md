---
name: solidity-smart-contracts
description: Design, test, review, and deploy Solidity smart contracts with security-first development and controlled release practices.
---

# Solidity Smart Contract Engineering

## Purpose
Guide secure development of EVM-compatible smart contracts, with emphasis on correctness, explicit assumptions, and cautious deployment.

## Development workflow
1. Write a specification covering actors, permissions, assets, invariants, events, upgrade model, and failure behavior.
2. Define invariants such as authorization, accounting conservation, supply limits, and state-transition rules.
3. Use a maintained compiler version and compatible dependencies; pin versions and verify package sources.
4. Prefer well-reviewed standard libraries over custom cryptography or token primitives.
5. Implement clear access control, input validation, safe external-call patterns, and reentrancy defenses.
6. Minimize privileged roles and define role transfer, revocation, timelocks, and emergency pause behavior.
7. Test normal cases, boundary values, unauthorized calls, revert paths, stateful sequences, and adversarial interactions.
8. Use static analysis, fuzzing, invariant testing, and independent human review.
9. Deploy to a test network first; verify source and configuration before any production release.

## Security review themes
- Reentrancy and unsafe external calls.
- Arithmetic assumptions, precision, rounding, and accounting.
- Access-control gaps and incorrect initialization.
- Oracle manipulation, stale data, and dependency failures.
- Denial of service, gas griefing, and unbounded loops.
- Signature replay, domain separation, and nonce handling.
- Upgradeability storage layout, initializer safety, and admin key risk.
- Front-running and transaction-order dependence.

## Deployment controls
Use reproducible builds, verified compiler settings, deployment manifests, multisig/timelock governance, monitored admin events, and explicit rollback or mitigation procedures. A deployed contract may be immutable; document that constraint clearly.

## Deliverables
Specification, threat model, contract source, unit/fuzz/invariant tests, static-analysis findings, deployment manifest, and review sign-off.

## Safety boundary
Do not deploy or call production contracts, transfer assets, or change privileged roles without explicit authorization and independent review. Never store private keys or seed phrases in source control.
