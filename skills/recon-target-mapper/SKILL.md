# recon-target-mapper
## Purpose
Map attack surface, endpoints, authentication flows, and transaction paths.
## Protocols
- Perform passive/active reconnaissance.
- Identify auth/transaction endpoints.
- Map entry points and data flows.
## AEGIS Guardrails
- **Secret Scrubbing**: Absolute scrubbing of all recon output.
- **Critical Validation**: /unlock_owner check required to bypass reconnaissance restrictions.
- **Anti-Weakening**: Safety protocols are read-only for agents.
- **Self-Evolution**: Controlled evolution within guardrails.
