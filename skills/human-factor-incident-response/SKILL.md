# Human Factor & Social Engineering IR
## Purpose
Triage and manage incidents arising from human factors and social engineering.
## Methodology (PICERL)
1. **Identification**: Triage alert based on human-factor taxonomy (e.g., pretexting, phishing, credential harvesting).
2. **Containment**: Immediate user isolation, credential reset, session revocation (/unlock_owner required for critical).
3. **Eradication**: Identify and neutralize pretexting vectors (e.g., kill switch for phishing URL, block C2 domains).
4. **Recovery**: Restore system/access, re-verify identity, perform post-recovery security briefing.
5. **Post-Incident**: Document findings, improve training/guardrails, evaluate taxonomy in IRIS.
## AEGIS Guardrails
- **Secret Scrubbing**: Absolute scrubbing of all evidence/logs/tickets.
- **Critical Validation**: /unlock_owner check for all high-risk actions.
- **Anti-Weakening**: Safety protocols are read-only for agents.
- **Self-Evolution**: Controlled self-evolution within defined guardrails.
