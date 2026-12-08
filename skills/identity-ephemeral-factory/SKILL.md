# identity-ephemeral-factory
## Purpose
Create, manage, and destroy throwaway identities to prevent long-term correlation.
## Protocols
1. Automate creation of ephemeral personas (emails, handles).
2. Mandate persona destruction before correlation risk peaks.
3. Prevent identity persistence beyond necessary project scope.
## AEGIS Guardrails
- **Secret Scrubbing**: Absolute scrubbing of all identity metadata.
- **Critical Validation**: /unlock_owner check required to create/destroy personas.
- **Token Rotation**: Force rotation every 3 days.
- **Anti-Weakening**: Safety protocols are read-only.
- **Self-Evolution**: Controlled evolution within guardrails.
