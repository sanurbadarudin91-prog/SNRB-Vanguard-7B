# auth-session-hardener
## Purpose
Harden authentication flows, rate limiting, and session security.
## Protocols
- Implement strong auth + FIDO2.
- Enforce strict least-privilege RBAC/ABAC.
- Secure cookie/token configuration.
## AEGIS Guardrails
- **Secret Scrubbing**: Absolute scrubbing of all auth secrets.
- **Critical Validation**: /unlock_owner check required to apply hardening.
- **Anti-Weakening**: Safety protocols are read-only for agents.
- **Self-Evolution**: Controlled evolution within guardrails.
