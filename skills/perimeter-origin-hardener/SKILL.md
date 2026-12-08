# perimeter-origin-hardener
## Purpose
Strengthen origin security and restrict access to Edge/WAF.
## Protocols
1. Enforce mTLS for origin communication.
2. Mask origin IP from public exposure.
3. Validate and enforce proxy header integrity (e.g., CF header validation).
## AEGIS Guardrails
- **Secret Scrubbing**: Absolute scrubbing of all perimeter config.
- **Critical Validation**: /unlock_owner check required to modify origin hardening.
- **Anti-Weakening**: Safety protocols are read-only.
- **Self-Evolution**: Controlled evolution within guardrails.
