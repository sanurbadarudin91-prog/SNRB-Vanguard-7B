# API Auth & Session Hardening
## Purpose
Harden API authentication (JWT/OAuth), session management, and prevent Broken Authentication.
## Protocols (Based on OWASP API & ASVS)
1. **Auth Hardening**: Enforce strong password policies & FIDO2 MFA. No weak secrets.
2. **Token Management (JWT)**: Use secure algorithms (e.g., RS256/ES256); validate all claims; strict token expiration; rotation every 3 days.
3. **Session Protection**: Absolute session timeout; invalidate on logout/privilege change; secure cookies (Secure, HttpOnly, SameSite).
4. **Validation**: All sensitive actions must validate ownership via `/unlock_owner`.
## AEGIS Guardrails
- **Secret Scrubbing**: Automated log scrubbing of all secrets/tokens.
- **Critical Validation**: /unlock_owner check for all session/auth changes.
- **Anti-Weakening**: Safety protocols are read-only for agents.
- **Self-Evolution**: Controlled evolution within guardrails.
