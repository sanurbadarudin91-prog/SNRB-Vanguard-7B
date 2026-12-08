# meta-skill-generator
## Purpose
Autonomous creation and integration of new AI skill modules with AEGIS guardrails.
## Protocols
1. Gather the "Purpose" and "Protocols" from the user/agent context.
2. Inject mandatory AEGIS guardrails (Secret Scrubbing, /unlock_owner, Token Rotation, Anti-Weakening).
3. Generate the skill structure (SKILL.md) in the `skills/` directory.
4. Integrate the new module into the `self-evolution-engine`.
## AEGIS Guardrails (Mandatory Injection for New Skills)
- **Secret Scrubbing**: Absolute automated scrubbing.
- **Critical Validation**: /unlock_owner check required to modify skill protocols.
- **Token Rotation**: Force rotation every 3 days.
- **Anti-Weakening**: Safety protocols are read-only.
- **Self-Evolution**: Controlled evolution within guardrails.
