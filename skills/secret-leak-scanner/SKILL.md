# secret-leak-scanner
## Purpose
Detect exposed API keys, tokens, or credentials.
## Protocols
- Scan codebase/commits for hardcoded secrets.
- Check entropy and known patterns.
- Immediate invalidation if leaked.
## AEGIS Guardrails
- **Secret Scrubbing**: Absolute scrubbing of all scan results.
- **Critical Validation**: /unlock_owner check required to bypass scan/invalidation.
- **Anti-Weakening**: Safety protocols are read-only for agents.
- **Self-Evolution**: Controlled evolution within guardrails.
