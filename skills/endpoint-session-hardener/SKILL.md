# endpoint-session-hardener
## Purpose
Secure local endpoints and active sessions against hijacking.
## Protocols
1. Enforce strict device/session locking.
2. Manage and expire tokens actively.
3. Restrict browser/application permissions.
## AEGIS Guardrails
- **Secret Scrubbing**: Absolute scrubbing of all session/device data.
- **Critical Validation**: /unlock_owner check required to override hardening.
- **Token Rotation**: Force rotation every 3 days.
- **Anti-Weakening**: Safety protocols are read-only.
- **Self-Evolution**: Controlled evolution within guardrails.
