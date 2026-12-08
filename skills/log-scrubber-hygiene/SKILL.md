# Log Scrubber Hygiene
## Purpose
Sanitize logs and system output of secrets and PII.
## Protocols
1. **Masking**: Apply redaction patterns to all structured/unstructured log output.
2. **Filtering**: Sanitize log level, remove verbose/sensitive system state.
3. **Hygiene**: Enforce clean log streams.
## AEGIS Guardrails
- **Secret Scrubbing**: Absolute scrubbing of all log output.
- **Critical Validation**: /unlock_owner check required to modify scrubbing rules.
- **Anti-Weakening**: Safety protocols are read-only for agents.
- **Self-Evolution**: Controlled evolution within guardrails.
