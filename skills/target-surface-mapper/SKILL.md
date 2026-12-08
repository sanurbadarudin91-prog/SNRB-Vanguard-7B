# target-surface-mapper
## Purpose
Map attack surface: endpoints, auth flows, transaction paths.
## Protocols
1. Perform automated passive/active reconnaissance.
2. Inventory all authentication and transaction endpoints.
3. Map critical data entry points.
## AEGIS Guardrails
- **Secret Scrubbing**: Absolute scrubbing of all mapped data.
- **Critical Validation**: /unlock_owner check required to modify mapping rules.
- **Anti-Weakening**: Safety protocols are read-only.
- **Self-Evolution**: Controlled evolution within guardrails.
