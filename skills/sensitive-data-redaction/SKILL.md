# Sensitive Data Redaction
## Purpose
Discover and redact PII/PHI data (Microsoft Presidio integration).
## Protocols
1. **Discovery**: Catalog data types; automate PII scanning on input.
2. **Redaction**: Replace sensitive data with masks (e.g., [REDACTED]) before persistence.
3. **Storage**: Never store unredacted sensitive data.
## AEGIS Guardrails
- **Secret Scrubbing**: Absolute scrubbing of all PII/secrets.
- **Critical Validation**: /unlock_owner check required to access original sensitive data.
- **Anti-Weakening**: Safety protocols are read-only for agents.
- **Self-Evolution**: Controlled evolution within guardrails.
