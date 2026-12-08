# sensitive-data-minimizer
## Purpose
Minimize sensitive data exposure in API responses, error messages, and logs.
## Protocols
1. Endpoint-level filtering (return only required fields).
2. Mask PII in all outbound responses.
3. Replace verbose errors with generic codes.
## AEGIS Guardrails
- **Secret Scrubbing**: Absolute scrubbing of all sensitive response content.
- **Critical Validation**: /unlock_owner check required for minimization rule overrides.
- **Anti-Weakening**: Safety protocols are read-only.
- **Self-Evolution**: Controlled evolution within guardrails.
