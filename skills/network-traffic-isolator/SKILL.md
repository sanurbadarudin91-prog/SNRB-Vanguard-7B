# network-traffic-isolator
## Purpose
Isolate network connections per role/environment to prevent cross-leakage.
## Protocols
1. Enforce per-role proxy/VPN/isolation.
2. Block DNS leaks, WebRTC, and session unification.
3. Validate connection headers.
## AEGIS Guardrails
- **Secret Scrubbing**: Scrub all network headers/proxy logs.
- **Critical Validation**: /unlock_owner check required to modify isolation rules.
- **Token Rotation**: Force rotation every 3 days.
- **Anti-Weakening**: Safety protocols are read-only.
- **Self-Evolution**: Controlled evolution within guardrails.
