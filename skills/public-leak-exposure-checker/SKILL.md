# public-leak-exposure-checker
## Purpose
Assess exposure of private data/credentials in public leaks/configs.
## Protocols
1. Scan for leaked info in public data dumps.
2. Check for accidental misconfigurations (e.g., exposed buckets).
3. Immediate remediation/invalidation of leaked assets.
## AEGIS Guardrails
- **Secret Scrubbing**: Absolute scrubbing of all leak data.
- **Critical Validation**: /unlock_owner check required for leak handling.
- **Token Rotation**: Force rotation every 3 days.
- **Anti-Weakening**: Safety protocols are read-only.
- **Self-Evolution**: Controlled evolution within guardrails.
