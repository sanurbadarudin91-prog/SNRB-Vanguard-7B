# log-secret-scrubber
## Purpose
Filter secrets, tokens, PII, and credentials from logs, responses, and output before they are committed to persistent storage.
## Protocols
1. Implement middleware-level regex scanning for secrets/PII.
2. Integrate with Vault/KMS for secret redaction.
3. Enforce mandatory sanitization before any logging operation.
## AEGIS Guardrails
- **Secret Scrubbing**: Absolute automated log scrubbing.
- **Critical Validation**: /unlock_owner check required to modify scrubber rules.
- **Token Rotation**: Force rotation every 3 days.
- **Anti-Weakening**: Safety protocols are read-only.
- **Self-Evolution**: Controlled evolution within guardrails.
