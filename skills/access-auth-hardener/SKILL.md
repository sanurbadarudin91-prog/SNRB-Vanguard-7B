# access-auth-hardener
## Purpose
Strengthen authentication, RBAC/ABAC, and sensitive action limits.
## Protocols
1. Enforce FIDO2/phishing-resistant MFA.
2. Apply principle of least privilege.
3. Limit sensitive action frequency.
## AEGIS Guardrails
- **Secret Scrubbing**: Absolute scrubbing of all auth data.
- **Critical Validation**: /unlock_owner check for all hardening policy changes.
- **Anti-Weakening**: Safety protocols are read-only.
- **Self-Evolution**: Controlled evolution within guardrails.
