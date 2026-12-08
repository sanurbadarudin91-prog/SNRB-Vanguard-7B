# comms-metadata-hardener
## Purpose
Secure internet communication channels against metadata leakage.
## Protocols
1. Force E2EE (End-to-End Encryption) for all channels.
2. Disable link-unfurling and request-triggering previews.
3. Enforce relay/proxy usage for P2P/WebRTC to hide IP.
## AEGIS Guardrails
- **Secret Scrubbing**: Absolute scrubbing of all communication metadata.
- **Critical Validation**: /unlock_owner check required to bypass E2EE/relay.
- **Token Rotation**: Force rotation every 3 days.
- **Anti-Weakening**: Safety protocols are read-only.
- **Self-Evolution**: Controlled evolution within guardrails.
