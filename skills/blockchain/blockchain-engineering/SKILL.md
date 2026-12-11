---
name: blockchain-engineering
description: Understand and design blockchain applications, networks, wallets, transactions, consensus, and operational controls.
---

# Blockchain Engineering

## Purpose
Provide a practical engineering framework for evaluating and building blockchain-based systems without assuming that decentralization is always the right solution.

## Discovery and architecture
- Establish the business requirement and compare a conventional database/service design with a blockchain design.
- Identify participants, trust assumptions, governance, transaction finality, throughput, fees, privacy, and recovery needs.
- Distinguish public, permissioned, and private networks.
- Understand accounts, keys, addresses, transactions, blocks, consensus, validators, nodes, and mempools.
- Model on-chain and off-chain responsibilities; avoid placing sensitive personal data directly on public ledgers.

## Application workflow
1. Select a network based on security model, ecosystem maturity, operational cost, tooling, and user needs.
2. Define wallet interaction and transaction lifecycle, including pending, confirmed, failed, and reverted states.
3. Use established SDKs and maintained client libraries; pin versions and verify package provenance.
4. Treat transaction simulation and fee estimation as advisory, not guarantees.
5. Design for retries, duplicate submissions, reorgs/finality, RPC failures, and chain-specific limits.
6. Monitor node/RPC health, transaction outcomes, balances, and operational alerts.
7. Document upgrade, incident, key recovery, and business continuity procedures.

## Security controls
Use hardware-backed or managed key custody where appropriate, least-privilege signer roles, multisignature controls for critical treasury actions, separation of duties, address allowlists when justified, and independent transaction review. Never commit seed phrases, private keys, signing files, or production secrets.

## Evaluation checklist
Is a blockchain necessary? Who governs upgrades? How is finality defined? What happens during a chain halt or reorganization? Are fees and privacy acceptable? Can users recover access? Are third-party bridges and oracles introducing trust dependencies?

## Deliverables
Architecture decision record, trust-boundary diagram, transaction state model, threat model, key-management policy, and operational runbook.

## Safety boundary
Use test networks for experiments. Never move user funds or alter production contracts without explicit human authorization and independent review.
