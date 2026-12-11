---
name: algorithms-data-structures
description: Design, analyze, and implement core algorithms and data structures.
---

# Algorithms and Data Structures

## Problem analysis
Clarify input size, constraints, required output, ordering, mutation, memory limits, and performance targets. Choose a straightforward baseline before optimizing.

## Complexity
- Analyze time and auxiliary-space complexity using asymptotic notation.
- Consider best, average, and worst cases where relevant.
- Account for input distribution, recursion depth, memory allocation, and constant factors in real workloads.
- Compare algorithmic complexity against measured runtime on representative data.

## Core structures
- Arrays and dynamic arrays: indexing, resizing, traversal.
- Linked lists: pointer/reference safety and traversal costs.
- Stacks and queues: LIFO/FIFO workflows and amortized operations.
- Hash maps and sets: hashing, collisions, expected versus worst-case behavior.
- Trees, heaps, tries, and balanced search trees: ordering and priority operations.
- Graphs: adjacency lists/matrices, traversal, connectivity, shortest paths.
- Disjoint-set union: connectivity and component merging.

## Core algorithms
- Sorting and searching; know stability and in-place trade-offs.
- Binary search with explicit invariants and boundary handling.
- BFS/DFS for traversal and graph exploration.
- Greedy algorithms with a proof of the greedy choice.
- Dynamic programming with state, recurrence, base cases, and transition order.
- Divide-and-conquer and backtracking for structured search problems.
- Shortest path and minimum spanning tree algorithms under their preconditions.

## Correctness and testing
- State loop invariants or proof intuition for nontrivial algorithms.
- Test empty, singleton, duplicate, sorted, reverse-sorted, extreme, and malformed inputs.
- Use property-based and differential testing where useful.
- Guard integer overflow, recursion limits, and invalid indices.
- Benchmark with reproducible datasets; do not optimize based only on intuition.

## Output expectations
Explain correctness, complexity, assumptions, and trade-offs. Provide idiomatic code and tests for edge cases.
