---
name: robotics-systems-engineering
description: Plan and integrate robotics hardware, sensors, actuators, embedded software, control loops, simulation, and safety validation.
---

# Robotics Systems Engineering

## Purpose
Support systematic design and integration of robots that combine mechanical, electrical, embedded, perception, control, and software components.

## Requirements and architecture
Define operating environment, payload, range, speed, precision, duty cycle, power budget, communication, human interaction, and safety constraints. Decompose the system into mechanical structure, power, compute, sensing, actuation, control, communications, and supervisory software.

## Development workflow
1. Write measurable requirements and identify hazards, foreseeable misuse, and safe states.
2. Select sensors and actuators based on range, accuracy, latency, environmental rating, load, power, and interface.
3. Design power distribution, grounding, protection, thermal management, and emergency-stop behavior.
4. Separate real-time control from high-level planning where timing guarantees require it.
5. Define sensor calibration, coordinate frames, timestamps, synchronization, and uncertainty.
6. Develop control algorithms with bounded outputs, safe limits, watchdogs, and fault detection.
7. Validate in simulation and hardware-in-the-loop before controlled physical trials.
8. Test normal operation, edge cases, communication loss, sensor failure, actuator faults, and emergency stop.
9. Record firmware/software versions, wiring, calibration, test results, and maintenance procedures.

## Integration practices
Use explicit message contracts, unit-aware interfaces, deterministic state machines, versioned configuration, and reproducible builds. Keep motor power and logic power appropriately separated and protected. Design connectors and enclosures for the operating environment.

## Safety validation
Establish physical test boundaries, low-energy commissioning modes, protective stops, operator access controls, and an emergency response plan. Do not test autonomous motion near people until risk assessment and safeguards are reviewed.

## Deliverables
System architecture, hazard analysis, bill of materials, wiring and interface diagrams, calibration procedures, simulation results, test plan, and maintenance runbook.

## Safety boundary
A software stop is not necessarily a safety-rated emergency stop. High-energy actuators, mobile platforms, and human-robot interaction require qualified engineering review and applicable standards.
