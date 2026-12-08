# identity-compartmentalizer
## Purpose
Enforce strict separation between work, project, and personal identities.
## Protocols
1. Mandate distinct email/handle/persona per context.
2. Prevent cross-identity account usage.
3. Audit for inadvertent identity mixing.
## AEGIS Guardrails
- **Secret Scrubbing**: Scrub all cross-persona identity links.
- **Critical Validation**: /unlock_owner check required to modify compartmentalization rules.
- **Token Rotation**: Force rotation every 3 days.
- **Anti-Weakening**: Safety protocols are read-only.
- **Self-Evolution**: Controlled evolution within guardrails.
