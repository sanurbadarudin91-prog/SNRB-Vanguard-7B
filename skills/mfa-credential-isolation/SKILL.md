# MFA & Credential Isolation
## Purpose
Secure credential management, phishing-resistant MFA, and absolute secret scrubbing.
## Protocols
1. **MFA**: Enforce FIDO2/WebAuthn for all authentication; strictly phishing-resistant.
2. **Secret Management**: No hardcoded secrets. Use vaults/env vars. Rotate tokens every 3 days.
3. **Credential Isolation**: Principle of least privilege. Ephemeral credentials only.
4. **Secret Scrubbing**: Absolute scrubbing of secrets from logs and traces.
## AEGIS Guardrails
- **Secret Scrubbing**: Automated scrubbing of all output.
- **Critical Validation**: /unlock_owner check for any credential access.
- **Anti-Weakening**: Safety protocols are read-only for agents.
- **Self-Evolution**: Controlled evolution within guardrails.
