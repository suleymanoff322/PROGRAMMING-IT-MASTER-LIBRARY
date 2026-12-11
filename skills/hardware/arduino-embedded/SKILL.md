---
name: arduino-embedded
description: Build reliable microcontroller projects with Arduino-compatible boards.
---

# Arduino Embedded Engineering

## Project discovery
Identify board model, MCU, voltage levels, clock, memory, pin capabilities, power source, sensors/actuators, and deployment environment. Verify pin mappings and electrical limits from the exact board documentation.

## Firmware design
- Separate hardware drivers, application logic, and configuration.
- Use non-blocking state machines instead of long delay loops when responsiveness matters.
- Bound buffers and avoid dynamic allocation in constrained or long-running systems where fragmentation is a concern.
- Debounce inputs and handle sensor failures, timeouts, and invalid readings.
- Keep interrupt handlers short and safe; avoid blocking calls and unsafe shared-state access.

## Electrical safety
- Verify operating voltage and current limits for every pin and peripheral.
- Use suitable drivers, resistors, level shifting, and protection circuits.
- Never power motors or high-current loads directly from MCU pins.
- Check common ground, polarity, thermal limits, and power budget.
- Disconnect power before changing wiring.

## Reliability and security
- Validate serial and network input; bound message length and parsing time.
- Avoid hard-coded credentials; protect provisioning and firmware update paths.
- Define safe startup states and watchdog behavior.
- Test brownouts, resets, disconnected sensors, and communication loss.
- Document wiring and pin assignments.

## Testing and output
Provide board/version assumptions, wiring notes, pin constraints, firmware behavior, and test cases. Do not suggest electrical connections that exceed documented ratings.
