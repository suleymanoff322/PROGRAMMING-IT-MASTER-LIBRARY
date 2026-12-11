---
name: tcp-ip-engineering
description: Diagnose TCP, UDP, IP, ports, sockets, and transport-layer behavior.
---

# TCP/IP Protocol Engineering

## TCP
- Understand the three-way handshake, sequence/acknowledgment numbers, retransmission, congestion control, window scaling, and FIN/RST behavior.
- Distinguish connection establishment from application readiness.
- Diagnose retransmission, zero-window, reset, timeout, and asymmetric-routing symptoms using packet traces.
- Use keepalive and application timeouts deliberately; keepalive is not a substitute for request deadlines.

## UDP
- Understand datagram boundaries, loss, duplication, reordering, and lack of built-in delivery guarantees.
- Add application-level sequencing, integrity, retransmission, or congestion control only when protocol design requires it.
- Avoid assuming UDP is always faster or appropriate for a workload.

## IP and sockets
- Understand IPv4/IPv6 routing, fragmentation, path MTU discovery, TTL/hop limit, and ICMP behavior.
- Bind services to intended interfaces and address families.
- Use bounded socket buffers and explicit connection/read/write deadlines.
- Handle partial stream reads/writes and peer closure correctly.

## Troubleshooting
- Verify DNS, route, source address, firewall, NAT, listener binding, and service health independently.
- Use packet capture and socket diagnostics to identify where packets stop.
- Protect packet captures and logs because they may contain credentials or personal data.

## Security
- Use TLS for confidentiality and peer authentication at the application layer.
- Restrict exposed ports and management services.
- Test only systems and networks where authorization exists.

## Output expectations
Explain protocol state and likely failure location; provide platform-aware diagnostic commands without destructive side effects.
