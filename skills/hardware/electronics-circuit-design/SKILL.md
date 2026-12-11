---
name: electronics-circuit-design
description: Design and validate electronic circuits with component selection, power integrity, PCB practices, measurement, and electrical safety.
---

# Electronics Circuit Design

## Purpose
Guide safe and methodical design of low-voltage electronic circuits, from requirements and schematic capture through prototyping and validation.

## Requirements and constraints
Record supply ranges, current draw, signal levels, operating temperature, environmental conditions, size, cost, interfaces, load behavior, and applicable safety constraints. Identify whether the design connects to mains, batteries, motors, or other high-energy sources; those domains require qualified review.

## Design workflow
1. Define functional blocks and draw a system-level block diagram.
2. Select components from reputable manufacturers and verify lifecycle, datasheets, ratings, tolerances, and availability.
3. Build a power budget including startup/inrush, peak load, thermal dissipation, and derating.
4. Design input protection, reverse-polarity protection, current limiting, fusing, ESD, and transient protection as appropriate.
5. Check signal integrity, pull-ups/pull-downs, logic-level compatibility, grounding, decoupling, and connector pinouts.
6. Capture schematics with clear reference designators, net names, and revision control.
7. Review PCB layout for return paths, trace width/current, creepage/clearance, thermal behavior, mounting, and test access.
8. Prototype progressively with current-limited supplies and appropriate measurement equipment.
9. Validate under normal, boundary, startup/shutdown, and fault conditions; record measured results.

## Verification checklist
Confirm voltage/current margins, component temperature, polarity, connector orientation, short-circuit protection, grounding, noise susceptibility, and safe enclosure. Compare actual results with datasheet limits and design assumptions.

## Documentation
Maintain schematics, BOM, PCB revision, datasheet references, test procedure, calibration status of instruments, and known limitations.

## Safety boundary
Do not probe or modify mains or high-voltage circuits without qualified personnel, suitable isolation, correctly rated equipment, and required protective procedures. Never bypass fuses, interlocks, or protective earth.
