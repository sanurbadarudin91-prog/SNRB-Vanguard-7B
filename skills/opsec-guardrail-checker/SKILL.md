# opsec-guardrail-checker
## Purpose
Check operational hygiene, environment isolation, and leak prevention.
## Protocols
- Audit environment isolation regularly.
- Check for leaked traces/info.
- Verify environment cleanliness.
## AEGIS Guardrails
- **Secret Scrubbing**: Automated log scrubbing of all OpSec data.
- **Critical Validation**: /unlock_owner check required to modify OpSec rules.
- **Anti-Weakening**: Safety protocols are read-only for agents.
- **Self-Evolution**: Controlled evolution within guardrails.
