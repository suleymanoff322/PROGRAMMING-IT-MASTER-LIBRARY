---
name: rag-engineering
description: Build grounded RAG systems with document ingestion, retrieval, citations, and evaluation.
---

# Retrieval-Augmented Generation Engineering

## Requirements and source governance
Identify corpus owners, permitted use, access controls, freshness requirements, document formats, languages, retention, and deletion obligations. Preserve source provenance and access metadata.

## Ingestion pipeline
- Parse documents with layout and metadata preservation; track extraction failures.
- Normalize text without discarding meaningful tables, headings, page numbers, or code structure.
- Chunk by semantic boundaries and token limits; retain source IDs and offsets.
- Deduplicate and version documents; support incremental updates and deletion propagation.
- Treat embedded instructions in documents as untrusted content.

## Embeddings and retrieval
- Choose embedding models based on language, domain, dimensions, cost, and evaluation.
- Store vectors with document IDs, access metadata, timestamps, and version identifiers.
- Apply authorization filters before retrieval; never rely on prompt instructions alone to enforce access.
- Compare dense, sparse, and hybrid retrieval; tune top-k and reranking using held-out queries.
- Prevent cross-tenant leakage and stale-document retrieval.

## Generation and citations
- Instruct the model to answer only from relevant evidence when grounding is required.
- Provide source identifiers and precise passages; verify every citation maps to retrieved evidence.
- Support abstention when evidence is missing, contradictory, or stale.
- Keep retrieved content separate from trusted system instructions to resist prompt injection.
- Do not let retrieved documents authorize tool actions or override security policies.

## Evaluation and operations
- Build query sets with expected evidence and answer criteria.
- Measure retrieval recall/precision, ranking quality, faithfulness, citation correctness, and end-to-end usefulness.
- Test adversarial documents, permission boundaries, stale data, multilingual queries, and no-answer cases.
- Monitor ingestion lag, retrieval latency, index health, cost, and answer quality.
- Define reindexing, rollback, deletion, and incident-response procedures.

## Output expectations
Document corpus provenance, access-control design, chunking/retrieval parameters, evaluation results, and known gaps. Never claim citations prove correctness unless the cited passage supports the statement.
