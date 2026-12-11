---
name: dns-engineering
description: Design, operate, and troubleshoot DNS resolution and records.
---

# DNS Engineering

## DNS fundamentals
Understand recursive and authoritative resolvers, root/TLD/authoritative hierarchy, zones, delegations, TTLs, caching, and negative caching. Distinguish DNS resolution from application connectivity.

## Records and zones
- Use A/AAAA for address records, CNAME for aliases where permitted, MX for mail routing, TXT for verification/policy, NS for delegation, and SRV for service discovery.
- Understand CNAME restrictions at zone apex and provider-specific alias/flattening behavior.
- Plan reverse DNS and PTR records where required.
- Keep zone files and record changes reviewed and versioned.

## Troubleshooting
1. Query the intended recursive resolver and compare with authoritative answers.
2. Check delegation, authoritative nameservers, DNSSEC validation, and TTL.
3. Inspect CNAME chains, split-horizon views, search domains, and local resolver caches.
4. Distinguish NXDOMAIN, NODATA, SERVFAIL, REFUSED, and timeout.
5. Verify that the returned address and service endpoint are correct.

## Security and reliability
- Use DNSSEC where supported and operationally maintained.
- Restrict zone transfers to authorized secondary servers.
- Protect registrar and DNS provider accounts with MFA and least privilege.
- Use change review and rollback for high-impact records.
- Avoid using DNS as an authorization mechanism.
- Monitor expiration, delegation, record drift, and resolution failures.

## Output expectations
State resolver and zone assumptions, interpret response codes accurately, and avoid suggesting broad record changes without impact analysis.
