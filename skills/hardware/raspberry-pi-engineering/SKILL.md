---
name: raspberry-pi-engineering
description: Build Linux-based edge and embedded systems with Raspberry Pi devices.
---

# Raspberry Pi Engineering

## Device discovery
Confirm Raspberry Pi model, RAM, storage, OS image/version, boot medium, peripherals, power supply, and intended role. Check supported OS and hardware interfaces for the exact model.

## OS and system design
- Use a supported OS image and apply security updates.
- Configure users, SSH, firewall, and services with least privilege.
- Use systemd units with explicit dependencies, restart policies, and resource limits.
- Keep application data separate from the OS where practical and plan for storage wear.
- Use read-only or resilient filesystem strategies when frequent power loss is expected.

## Hardware interfaces
- Verify GPIO voltage and current limits; Raspberry Pi GPIO is not 5V tolerant.
- Use appropriate level shifters, drivers, isolation, and protection circuits.
- Validate I2C, SPI, UART, camera, and USB device compatibility.
- Avoid powering high-current peripherals from GPIO pins.

## Reliability and security
- Use SSH keys and disable password login where operationally appropriate.
- Keep secrets out of source code and logs.
- Restrict network services and update packages regularly.
- Monitor temperature, storage health, memory, and service status.
- Plan backup, restore, and remote recovery procedures.

## Output expectations
State device and OS assumptions, include safe wiring constraints, service hardening, and recovery steps. Do not recommend exposing remote administration directly to the public internet.
