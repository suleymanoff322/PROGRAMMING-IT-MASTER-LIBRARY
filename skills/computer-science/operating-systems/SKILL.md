---
name: operating-systems
description: Understand processes, threads, memory, filesystems, scheduling, and OS interfaces.
---

# Operating Systems Engineering

## Core concepts
Understand the boundary between user mode and kernel mode, system calls, interrupts, context switching, processes, threads, scheduling, and resource isolation.

## Processes and concurrency
- Distinguish process address spaces from threads sharing an address space.
- Understand lifecycle, signals, handles, file descriptors, and process supervision.
- Use synchronization primitives deliberately: mutexes, semaphores, condition variables, atomics, and message passing.
- Identify races, deadlocks, starvation, priority inversion, and false sharing.
- Prefer structured concurrency and bounded worker pools in application design.

## Memory
- Understand virtual memory, paging, page faults, memory mapping, heap/stack behavior, and copy-on-write.
- Diagnose leaks, fragmentation, out-of-memory conditions, and swapping.
- Respect memory ownership and lifetime in low-level languages.
- Avoid unsafe assumptions about pointer validity and alignment.

## Storage and filesystems
- Understand file descriptors, permissions, metadata, journaling, caching, and durability.
- Distinguish buffered writes from durable persistence and use synchronization semantics appropriately.
- Handle partial reads/writes, interrupted operations, and filesystem errors.
- Apply least privilege and safe temporary-file handling.

## Networking and IPC
- Understand sockets, pipes, shared memory, message queues, and local RPC.
- Bound buffers and timeouts; handle partial messages and peer disconnects.
- Treat IPC and network payloads as untrusted input.

## Diagnostics
- Use platform-appropriate process, memory, I/O, and tracing tools.
- Correlate symptoms with CPU, memory pressure, disk latency, locks, and scheduler behavior.
- Reproduce issues with minimal workloads and collect diagnostics without exposing sensitive data.

## Output expectations
State OS/platform assumptions, explain concurrency and memory implications, and distinguish portable behavior from platform-specific details.
