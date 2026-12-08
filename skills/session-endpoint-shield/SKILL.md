# session-endpoint-shield
## Purpose
Harden sessions and endpoints against hijacking and unauthorized access.
## Protocols
1. Require hardware-backed 2FA/FIDO2.
2. Regularly audit and terminate unknown active devices.
3. Validate session integrity against known endpoints.
## AEGIS Guardrails
- **Secret Scrubbing**: Absolute scrubbing of session token data.
- **Critical Validation**: /unlock_owner check required to modify session rules.
- **Token Rotation**: Force rotation every 3 days.
- **Anti-Weakening**: Safety protocols are read-only.
- **Self-Evolution**: Controlled evolution within guardrails.
