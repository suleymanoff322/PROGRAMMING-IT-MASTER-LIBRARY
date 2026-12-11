---
name: api-authentication-security
description: Implement secure identity, token validation, authorization, and session controls for APIs.
---

# API Authentication and Authorization

## Threat-model first
Identify clients, trust boundaries, token issuers, data sensitivity, attacker capabilities, session lifetime, and recovery requirements. Distinguish authentication (who is calling) from authorization (what they may do).

## Protocol selection
- Prefer established OAuth 2.0 and OpenID Connect flows; do not invent a token protocol.
- Use Authorization Code with PKCE for public clients and appropriate confidential-client authentication for server applications.
- Avoid implicit and resource-owner-password flows for new systems.
- Validate issuer, audience, signature, expiry, not-before, and permitted algorithms using trusted issuer metadata and maintained libraries.
- Do not accept unsigned tokens or choose verification algorithms from untrusted token headers.

## Token and session handling
- Keep access tokens short-lived and scope them narrowly.
- Store refresh tokens securely, rotate them, detect reuse where supported, and provide revocation.
- Never put bearer tokens in URLs, logs, analytics, or error messages.
- For browser cookies, use Secure, HttpOnly, and an appropriate SameSite policy; add CSRF defenses when cookie authentication is used.
- Define logout, session expiry, device/session review, account recovery, and credential rotation behavior.

## Authorization
- Enforce authorization server-side on every request and every object.
- Apply least privilege and deny by default.
- Check tenant boundaries, ownership, role, scope, and resource state; avoid trusting client-supplied role or user IDs.
- Separate administrative privileges and require stronger controls for sensitive actions.
- Re-evaluate authorization after role, membership, or account status changes.

## Passwords and MFA
- Use a maintained password-hashing algorithm such as Argon2id or an appropriately configured alternative; never encrypt or store plaintext passwords.
- Use unique salts and tune cost parameters to deployment capacity.
- Support phishing-resistant MFA where feasible; protect enrollment, recovery codes, and factor reset flows.
- Rate-limit login, recovery, and verification endpoints and monitor credential-stuffing signals.

## Common failure modes
- JWT decoding without cryptographic validation.
- Confusing a valid signature with authorization.
- Accepting tokens for the wrong audience or issuer.
- Long-lived refresh tokens without rotation/revocation.
- Missing object-level authorization and cross-tenant checks.
- Logging secrets or exposing detailed authentication errors.

## Testing and operations
- Test expired, malformed, wrong-issuer, wrong-audience, revoked, and tampered tokens.
- Test privilege escalation, IDOR, cross-tenant access, CSRF, replay, and account recovery abuse.
- Use secure secret storage, key rotation, TLS, dependency patching, and security monitoring.
- Follow current protocol specifications and provider guidance; version-specific behavior must be verified.

## Output expectations
Explain trust boundaries and assumptions. Provide safe, maintained-library examples and negative authorization tests. Never request or reproduce live secrets, bypass authentication, or weaken production controls without explicit approval.
