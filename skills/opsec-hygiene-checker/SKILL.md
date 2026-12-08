# opsec-hygiene-checker
## Purpose
Ensure operational cleanliness, isolation, and leak prevention.
## Protocols
1. Regularly audit env isolation.
2. Remove all temp files/traces after task completion.
3. Verify environment clean state.
## AEGIS Guardrails
- **Secret Scrubbing**: Absolute scrubbing of all traces.
- **Critical Validation**: /unlock_owner check for environment modification.
- **Anti-Weakening**: Safety protocols are read-only.
- **Self-Evolution**: Controlled evolution within guardrails.
