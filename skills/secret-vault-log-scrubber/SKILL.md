# secret-vault-log-scrubber
## Purpose
Enforce secure secret storage, rotation, and log scrubbing.
## Protocols
- Use Vault for secrets; NO static secrets.
- Mandatory 3-day secret/token rotation.
- Automate log scrubbing for PII/secrets.
## AEGIS Guardrails
- **Secret Scrubbing**: Automated log scrubbing of all secrets.
- **Critical Validation**: /unlock_owner check required to modify scrubbing rules.
- **Anti-Weakening**: Safety protocols are read-only for agents.
- **Self-Evolution**: Controlled evolution within guardrails.
