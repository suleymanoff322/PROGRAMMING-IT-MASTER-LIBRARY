---
name: computer-networks
description: Explain and troubleshoot network layers, addressing, routing, and transport protocols.
---

# Computer Networking Fundamentals

## Model and addressing
Use the TCP/IP model as a practical framework and understand its relationship to OSI layers. Distinguish MAC addresses, IP addresses, ports, and application identifiers. Explain IPv4 and IPv6 addressing, subnet masks, CIDR, private ranges, and default gateways.

## Ethernet and switching
- Understand frames, MAC learning, VLANs, trunking, broadcast domains, and ARP/Neighbor Discovery.
- Diagnose duplex, MTU, VLAN, and switching issues systematically.
- Avoid assuming that link connectivity proves application reachability.

## IP routing
- Understand routing tables, longest-prefix match, static routes, dynamic routing concepts, NAT, and path selection.
- Trace source/destination addresses and ports across each network boundary.
- Distinguish routing failures from firewall drops and DNS failures.

## Transport
- Explain TCP connection setup/teardown, retransmission, congestion control, flow control, and connection state.
- Understand UDP datagrams, loss, reordering, and application-level reliability.
- Use packet captures carefully and protect captured payloads as potentially sensitive.

## Troubleshooting workflow
1. Confirm physical/link state and interface configuration.
2. Verify address, subnet, gateway, and route.
3. Test local gateway and destination reachability.
4. Check DNS resolution separately from IP connectivity.
5. Inspect TCP/UDP port reachability and firewall policy.
6. Examine MTU, latency, loss, and packet captures.
7. Validate application and server behavior.

## Security
- Segment networks and apply least-privilege firewall rules.
- Use secure management protocols and authenticated administrative access.
- Avoid exposing management interfaces to public networks.
- Treat network scans and tests as authorized activity only.

## Output expectations
Show the layer at which a fault is likely, provide safe diagnostic steps, and state assumptions. Never suggest disruptive tests on networks without authorization.
