# Session Containment & Revocation Playbook
## Purpose
Emergency session isolation, token revocation, and high-level cross-session escalation prevention.
## Protocols (Based on IRIS-IR & OWASP Secure Agent)
1. **Rapid Containment**: Immediately revoke compromised sessions/tokens upon alert. Log all containment actions in an auditable case management system.
2. **Evidence Preservation**: All IR artifacts must be SHA-256 fingerprinted and tracked for chain of custody.
3. **Session Controls**: Enforce strict tool/namespace allowlists; restrict cross-session communication.
4. **Token Lifecycle**: Mandatory token rotation every 3 days.
## AEGIS Guardrails
- **Secret Scrubbing**: Absolute secret scrubbing for all logs and case notes.
- **Critical Validation**: Critical actions (e.g., isolation, revocation) require `/unlock_owner` check.
- **Anti-Weakening**: Safety protocols are read-only for agents.
- **Self-Evolution**: Controlled self-evolution within defined guardrails.
