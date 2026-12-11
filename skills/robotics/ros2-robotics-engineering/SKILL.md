---
name: ros2-robotics-engineering
description: Build modular robotics applications with ROS 2 nodes, topics, services, actions, QoS, launch systems, and simulation workflows.
---

# ROS 2 Robotics Engineering

## Purpose
Structure robotics software using ROS 2 communication patterns, lifecycle management, simulation, and safety-aware integration.

## Architecture concepts
Understand nodes, topics, services, actions, parameters, launch files, packages, executors, callback groups, lifecycle nodes, and DDS-based discovery. Define message ownership and coordinate-frame conventions before integration.

## Development workflow
1. Specify robot functions, timing constraints, sensor/actuator interfaces, and safe states.
2. Decompose components into nodes with clear responsibilities and versioned message contracts.
3. Select topic, service, or action semantics based on continuous streams, short request/response, or long-running goals.
4. Configure QoS deliberately for reliability, durability, history depth, and deadline/liveliness requirements.
5. Use launch files and parameters for repeatable environment-specific configurations.
6. Add lifecycle transitions, health checks, diagnostics, and supervised startup/shutdown.
7. Simulate sensors, dynamics, and interactions before controlled hardware testing.
8. Validate timing, dropped messages, discovery behavior, network segmentation, and recovery after node failure.
9. Maintain reproducible builds, package dependencies, recorded bag data, and versioned robot descriptions.

## Reliability and security
Restrict middleware discovery and network exposure to the intended robot network. Protect control interfaces, validate command bounds, authenticate remote operators where supported, and fail safe on communication loss. Do not assume topic names or network isolation provide authorization.

## Testing
Use unit tests for logic, integration tests for node interfaces, launch tests for system wiring, simulation for behavior, and hardware-in-the-loop for timing and device interactions. Keep physical tests guarded and supervised.

## Deliverables
Node graph, interface definitions, QoS policy, launch/configuration files, simulation scenarios, test reports, and operations runbook.

## Safety boundary
Never connect unvalidated autonomy code to powered actuators without staged commissioning, physical safeguards, emergency stop, and qualified safety review.
