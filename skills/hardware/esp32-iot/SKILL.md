---
name: esp32-iot
description: Develop secure connected-device firmware for ESP32 platforms.
---

# ESP32 and IoT Engineering

## Platform discovery
Confirm exact ESP32 variant, board, ESP-IDF or Arduino core version, flash/PSRAM, radio capabilities, power source, peripherals, and deployment region. Check chip and module datasheets for pin and voltage restrictions.

## Firmware architecture
- Separate drivers, connectivity, application logic, storage, and update management.
- Use event-driven tasks and queues with bounded stack, heap, and message sizes.
- Protect shared state with appropriate synchronization; avoid blocking high-priority tasks.
- Handle Wi-Fi reconnects, DNS failures, broker outages, and timeouts without busy loops.
- Monitor heap, task stack high-water marks, watchdog events, and reset reasons.

## Connectivity and security
- Use TLS with certificate validation for network services.
- Do not disable certificate verification to make a connection succeed.
- Store device credentials securely; avoid embedding fleet-wide shared secrets.
- Use unique device identity, least-privilege broker/API permissions, and credential rotation.
- Protect provisioning and debug interfaces; disable or restrict production debug access.
- Use signed firmware updates and verify image authenticity before installation.

## OTA and resilience
- Use supported OTA partitioning and rollback mechanisms.
- Verify image integrity and authenticity before booting new firmware.
- Preserve a recovery path for interrupted updates and power loss.
- Test weak Wi-Fi, broker downtime, clock issues, and corrupted configuration.

## Hardware and safety
- Verify GPIO input/output limits, boot-strapping pins, ADC characteristics, antenna layout, and power supply requirements for the exact board.
- Keep relay, motor, and mains circuits isolated and use qualified hardware design.
- Never connect mains voltage directly to low-voltage development boards.

## Output expectations
State chip/SDK version and network threat model. Include secure provisioning, OTA rollback, and failure tests. Do not weaken TLS or bypass firmware verification.
