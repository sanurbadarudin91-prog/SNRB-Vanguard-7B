# network-leak-auditor
## Purpose
Audit connection pathways for IP, DNS, and WebRTC leaks.
## Protocols
1. Test for IP/DNS leaks during proxy/VPN activity.
2. Probe WebRTC for hidden public IP exposure.
3. Validate protocol-level leak resistance.
## AEGIS Guardrails
- **Secret Scrubbing**: Absolute scrubbing of all audit network logs.
- **Critical Validation**: /unlock_owner check required for audit override.
- **Token Rotation**: Force rotation every 3 days.
- **Anti-Weakening**: Safety protocols are read-only.
- **Self-Evolution**: Controlled evolution within guardrails.
