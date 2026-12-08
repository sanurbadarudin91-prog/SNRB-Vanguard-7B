# zero-trust-admin-guard
## Purpose
Implement strict RBAC, JIT access, and session enforcement for admin panels.
## Protocols
1. Require role-based checks for ALL admin handlers.
2. Enforce ephemeral session tokens with strict expiration.
3. Apply JIT (Just-in-Time) access for privilege escalation.
## AEGIS Guardrails
- **Secret Scrubbing**: Absolute scrubbing of all admin session data.
- **Critical Validation**: /unlock_owner check required for any admin rule bypass.
- **Anti-Weakening**: Safety protocols are read-only.
- **Self-Evolution**: Controlled evolution within guardrails.
