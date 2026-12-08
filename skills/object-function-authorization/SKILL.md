# Object & Function Authorization Hardening
## Purpose
Prevent Broken Access Control (BOLA/BFLA) and enforce high-level access integrity.
## Protocols (Based on OWASP)
1. **BOLA Prevention**: Validate object ownership on every request (`/unlock_owner` required for owner modification).
2. **BFLA Prevention**: Default-deny for all functions; explicit RBAC/ABAC enforcement.
3. **Access Integrity**: Cryptographic validation of access tokens/scopes; avoid ID/slug predictability.
4. **Authz Logic**: Always enforce at the server layer, never trust client-provided scopes.
## AEGIS Guardrails
- **Secret Scrubbing**: Automated log scrubbing of all secrets/tokens.
- **Critical Validation**: `/unlock_owner` check for all unauthorized access attempts or privilege changes.
- **Anti-Weakening**: Safety protocols are read-only for agents.
- **Self-Evolution**: Controlled evolution within guardrails.
